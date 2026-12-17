# LSAccountEquipmentController runtime API

- Module: LSAccountEquipmentController
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T13:03:46Z
- Symbols: 70
- Resources: 0

## Runtime symbols

### LSAccountEquipmentController

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 27, 
  "attribute_names": [
    "BigWorld", 
    "GUI_ITEM_TYPE", 
    "IConnectionManager", 
    "IItemsCache", 
    "IS_DEVELOPMENT", 
    "LSAccountEquipmentController", 
    "LSInventorySessionCache", 
    "_ExpendableEquipment", 
    "_ExtConsumables", 
    "_ExtExpendableEquipment", 
    "_logger", 
    "absolute_import", 
    "dependency", 
    "devSetAutoMaintenanceEnabled", 
    "devSetLayout", 
    "functools", 
    "g_currentVehicle", 
    "g_playerEvents", 
    "getDiffID", 
    "getLSConsumables", 
    "last_stand_constants", 
    "logging", 
    "ls_account_commands", 
    "synchronizeDicts", 
    "vehicles", 
    "viewvalues", 
    "weakref"
  ]
}

### LSAccountEquipmentController.GUI_ITEM_TYPE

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

### LSAccountEquipmentController.IConnectionManager

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 30, 
  "attribute_names": [
    "areaID", 
    "availableHosts", 
    "checkClientServerVersions", 
    "connectionMethod", 
    "databaseID", 
    "disconnect", 
    "initiateConnection", 
    "isAvailablePeriphery", 
    "isConnected", 
    "isDisconnected", 
    "isStandalone", 
    "lastLoginName", 
    "loginName", 
    "onConnected", 
    "onDisconnected", 
    "onKickWhileLoginReceived", 
    "onKickedFromServer", 
    "onLoggedOn", 
    "onPeripheryRoutingGroupUpdated", 
    "onQueued", 
    "onRejected", 
    "peripheryID", 
    "peripheryRoutingGroup", 
    "serverUserName", 
    "serverUserNameShort", 
    "setKickedFromServer", 
    "setLastLogin", 
    "setPeripheryRoutingGroup", 
    "stopRetryConnection", 
    "url"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### LSAccountEquipmentController.IConnectionManager.areaID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "LSAccountEquipmentController.IConnectionManager"
}

### LSAccountEquipmentController.IConnectionManager.availableHosts

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "LSAccountEquipmentController.IConnectionManager"
}

### LSAccountEquipmentController.IConnectionManager.checkClientServerVersions

- Kind: method
- Signature: (self, clientVersion, serverVersion)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSAccountEquipmentController.IConnectionManager", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "clientVersion", 
      "serverVersion"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/connection_mgr.py", 
    "first_line": 92, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### LSAccountEquipmentController.IConnectionManager.connectionMethod

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "LSAccountEquipmentController.IConnectionManager"
}

### LSAccountEquipmentController.IConnectionManager.databaseID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "LSAccountEquipmentController.IConnectionManager"
}

### LSAccountEquipmentController.IConnectionManager.disconnect

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSAccountEquipmentController.IConnectionManager", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/connection_mgr.py", 
    "first_line": 77, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### LSAccountEquipmentController.IConnectionManager.initiateConnection

- Kind: method
- Signature: (self, params, password, serverName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSAccountEquipmentController.IConnectionManager", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "params", 
      "password", 
      "serverName"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/connection_mgr.py", 
    "first_line": 71, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### LSAccountEquipmentController.IConnectionManager.isAvailablePeriphery

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSAccountEquipmentController.IConnectionManager", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "peripheryID"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/connection_mgr.py", 
    "first_line": 68, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### LSAccountEquipmentController.IConnectionManager.isConnected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSAccountEquipmentController.IConnectionManager", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/connection_mgr.py", 
    "first_line": 89, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### LSAccountEquipmentController.IConnectionManager.isDisconnected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSAccountEquipmentController.IConnectionManager", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/connection_mgr.py", 
    "first_line": 83, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### LSAccountEquipmentController.IConnectionManager.isStandalone

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSAccountEquipmentController.IConnectionManager", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/connection_mgr.py", 
    "first_line": 86, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### LSAccountEquipmentController.IConnectionManager.lastLoginName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "LSAccountEquipmentController.IConnectionManager"
}

### LSAccountEquipmentController.IConnectionManager.loginName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "LSAccountEquipmentController.IConnectionManager"
}

### LSAccountEquipmentController.IConnectionManager.peripheryID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "LSAccountEquipmentController.IConnectionManager"
}

### LSAccountEquipmentController.IConnectionManager.peripheryRoutingGroup

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "LSAccountEquipmentController.IConnectionManager"
}

### LSAccountEquipmentController.IConnectionManager.serverUserName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "LSAccountEquipmentController.IConnectionManager"
}

### LSAccountEquipmentController.IConnectionManager.serverUserNameShort

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "LSAccountEquipmentController.IConnectionManager"
}

### LSAccountEquipmentController.IConnectionManager.setKickedFromServer

- Kind: method
- Signature: (self, reason, kickReasonType, expiryTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSAccountEquipmentController.IConnectionManager", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "reason", 
      "kickReasonType", 
      "expiryTime"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/connection_mgr.py", 
    "first_line": 80, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### LSAccountEquipmentController.IConnectionManager.setLastLogin

- Kind: method
- Signature: (self, email)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSAccountEquipmentController.IConnectionManager", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "email"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/connection_mgr.py", 
    "first_line": 95, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### LSAccountEquipmentController.IConnectionManager.setPeripheryRoutingGroup

- Kind: method
- Signature: (self, routingGroup, availableHosts)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSAccountEquipmentController.IConnectionManager", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "routingGroup", 
      "availableHosts"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/connection_mgr.py", 
    "first_line": 98, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### LSAccountEquipmentController.IConnectionManager.stopRetryConnection

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSAccountEquipmentController.IConnectionManager", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/connection_mgr.py", 
    "first_line": 74, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### LSAccountEquipmentController.IConnectionManager.url

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "LSAccountEquipmentController.IConnectionManager"
}

### LSAccountEquipmentController.IItemsCache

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

### LSAccountEquipmentController.IItemsCache.compatVehiclesCache

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "LSAccountEquipmentController.IItemsCache"
}

### LSAccountEquipmentController.IItemsCache.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSAccountEquipmentController.IItemsCache", 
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

### LSAccountEquipmentController.IItemsCache.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSAccountEquipmentController.IItemsCache", 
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

### LSAccountEquipmentController.IItemsCache.items

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "LSAccountEquipmentController.IItemsCache"
}

### LSAccountEquipmentController.IItemsCache.onDisconnected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSAccountEquipmentController.IItemsCache", 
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

### LSAccountEquipmentController.IItemsCache.update

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSAccountEquipmentController.IItemsCache", 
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

### LSAccountEquipmentController.IItemsCache.waitForSync

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "LSAccountEquipmentController.IItemsCache"
}

### LSAccountEquipmentController.IS_DEVELOPMENT

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.bool"
}

### LSAccountEquipmentController.LSAccountEquipmentController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "EMPTY_LAYOUT", 
    "_LSAccountEquipmentController__devGetEqCompDescr", 
    "_createExtendedConsumables", 
    "devSetAutoMaintenanceEnabled", 
    "devSetLayout", 
    "getExtConsumables", 
    "getVehicleInventory", 
    "getVehicleLayout", 
    "getVehicleSettings", 
    "inventory", 
    "isVehicleAutoEquipEnabled", 
    "itemsCache", 
    "setAutoMaintenanceEnabled", 
    "updateSelectedEquipment"
  ], 
  "bases": [
    "BigWorld.StaticScriptComponent"
  ]
}

### LSAccountEquipmentController.LSAccountEquipmentController._LSAccountEquipmentController__devGetEqCompDescr

- Kind: method
- Signature: (self, equipment)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSAccountEquipmentController.LSAccountEquipmentController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "equipment"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/LSAccountEquipmentController.py", 
    "first_line": 214, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### LSAccountEquipmentController.LSAccountEquipmentController._createExtendedConsumables

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSAccountEquipmentController.LSAccountEquipmentController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicle"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/LSAccountEquipmentController.py", 
    "first_line": 179, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### LSAccountEquipmentController.LSAccountEquipmentController.devSetAutoMaintenanceEnabled

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSAccountEquipmentController.LSAccountEquipmentController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "isEnabled", 
      "invID"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "last_stand/scripts/client/LSAccountEquipmentController.py", 
    "first_line": 205, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### LSAccountEquipmentController.LSAccountEquipmentController.devSetLayout

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSAccountEquipmentController.LSAccountEquipmentController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "layout", 
      "invID"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "last_stand/scripts/client/LSAccountEquipmentController.py", 
    "first_line": 196, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### LSAccountEquipmentController.LSAccountEquipmentController.getExtConsumables

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSAccountEquipmentController.LSAccountEquipmentController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicle"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/LSAccountEquipmentController.py", 
    "first_line": 159, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### LSAccountEquipmentController.LSAccountEquipmentController.getVehicleInventory

- Kind: method
- Signature: (self, vehInvID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSAccountEquipmentController.LSAccountEquipmentController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehInvID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/LSAccountEquipmentController.py", 
    "first_line": 149, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### LSAccountEquipmentController.LSAccountEquipmentController.getVehicleLayout

- Kind: method
- Signature: (self, vehInvID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSAccountEquipmentController.LSAccountEquipmentController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehInvID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/LSAccountEquipmentController.py", 
    "first_line": 146, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### LSAccountEquipmentController.LSAccountEquipmentController.getVehicleSettings

- Kind: method
- Signature: (self, vehInvID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSAccountEquipmentController.LSAccountEquipmentController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehInvID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/LSAccountEquipmentController.py", 
    "first_line": 152, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### LSAccountEquipmentController.LSAccountEquipmentController.inventory

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "LSAccountEquipmentController.LSAccountEquipmentController"
}

### LSAccountEquipmentController.LSAccountEquipmentController.isVehicleAutoEquipEnabled

- Kind: method
- Signature: (self, vehInvID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSAccountEquipmentController.LSAccountEquipmentController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehInvID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/LSAccountEquipmentController.py", 
    "first_line": 155, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### LSAccountEquipmentController.LSAccountEquipmentController.setAutoMaintenanceEnabled

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSAccountEquipmentController.LSAccountEquipmentController", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "vehInvID", 
      "isEnabled", 
      "callback"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "last_stand/scripts/client/LSAccountEquipmentController.py", 
    "first_line": 170, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### LSAccountEquipmentController.LSAccountEquipmentController.updateSelectedEquipment

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSAccountEquipmentController.LSAccountEquipmentController", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "vehInvID", 
      "eqList", 
      "callback"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "last_stand/scripts/client/LSAccountEquipmentController.py", 
    "first_line": 162, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### LSAccountEquipmentController.LSInventorySessionCache

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "DATA_KEY", 
    "_LSInventorySessionCache__delCachedEquipment", 
    "_LSInventorySessionCache__deleteInstance", 
    "_onClientSynchronize", 
    "extendedInventoryCache", 
    "getCachedEquipment", 
    "init", 
    "inventory", 
    "vehInventoryInvalidator", 
    "vehObjsCache"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### LSAccountEquipmentController.LSInventorySessionCache._LSInventorySessionCache__delCachedEquipment

- Kind: method
- Signature: (cls, objID, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSAccountEquipmentController.LSInventorySessionCache", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "objID", 
      "_"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/LSAccountEquipmentController.py", 
    "first_line": 126, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### LSAccountEquipmentController.LSInventorySessionCache._LSInventorySessionCache__deleteInstance

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSAccountEquipmentController.LSInventorySessionCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/LSAccountEquipmentController.py", 
    "first_line": 118, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### LSAccountEquipmentController.LSInventorySessionCache._onClientSynchronize

- Kind: method
- Signature: (cls, isFullSync, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSAccountEquipmentController.LSInventorySessionCache", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "isFullSync", 
      "diff"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/LSAccountEquipmentController.py", 
    "first_line": 103, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### LSAccountEquipmentController.LSInventorySessionCache.getCachedEquipment

- Kind: method
- Signature: (cls, obj, initializer)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSAccountEquipmentController.LSInventorySessionCache", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "obj", 
      "initializer"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/LSAccountEquipmentController.py", 
    "first_line": 85, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### LSAccountEquipmentController.LSInventorySessionCache.init

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSAccountEquipmentController.LSInventorySessionCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/LSAccountEquipmentController.py", 
    "first_line": 74, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### LSAccountEquipmentController.LSInventorySessionCache.inventory

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSAccountEquipmentController.LSInventorySessionCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/LSAccountEquipmentController.py", 
    "first_line": 70, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### LSAccountEquipmentController.LSInventorySessionCache.vehInventoryInvalidator

- Kind: method
- Signature: (cls, params)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSAccountEquipmentController.LSInventorySessionCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "params"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/LSAccountEquipmentController.py", 
    "first_line": 95, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### LSAccountEquipmentController._ExpendableEquipment

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "_ExpendableEquipment__itemsFactory", 
    "_createItem", 
    "_getItemData"
  ], 
  "bases": [
    "gui.shared.gui_items.vehicle_equipment._Equipment"
  ]
}

### LSAccountEquipmentController._ExpendableEquipment._createItem

- Kind: method
- Signature: (self, intCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSAccountEquipmentController._ExpendableEquipment", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "intCD"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/vehicle_equipment.py", 
    "first_line": 342, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### LSAccountEquipmentController._ExpendableEquipment._getItemData

- Kind: method
- Signature: (self, item)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSAccountEquipmentController._ExpendableEquipment", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "item"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/vehicle_equipment.py", 
    "first_line": 345, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### LSAccountEquipmentController._ExtConsumables

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "installed", 
    "isAutoEquip", 
    "layout"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### LSAccountEquipmentController._ExtExpendableEquipment

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "_createItem"
  ], 
  "bases": [
    "gui.shared.gui_items.vehicle_equipment._ExpendableEquipment"
  ]
}

### LSAccountEquipmentController._ExtExpendableEquipment._createItem

- Kind: method
- Signature: (self, intCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSAccountEquipmentController._ExtExpendableEquipment", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "intCD"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/LSAccountEquipmentController.py", 
    "first_line": 57, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### LSAccountEquipmentController._logger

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

### LSAccountEquipmentController.devSetAutoMaintenanceEnabled

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "isEnabled", 
      "invID"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "last_stand/scripts/client/LSAccountEquipmentController.py", 
    "first_line": 37, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### LSAccountEquipmentController.devSetLayout

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "layout", 
      "invID"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "last_stand/scripts/client/LSAccountEquipmentController.py", 
    "first_line": 30, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### LSAccountEquipmentController.g_currentVehicle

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

### LSAccountEquipmentController.g_playerEvents

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 83, 
  "attribute_names": [
    {
      "name": "onPlayerEntityChangeCanceled", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAccountGlobalRatingChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onServerStatsReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onVehicleLockChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onEmptyBattleHintsQueue", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleJoined", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleRosterReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onDisconnected", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onObservedByEnemy", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAccountComponentsSynced", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleLeft", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAccountBecomePlayer", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onHideBattleHint", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onArenaJoinFailure", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onInventoryResync", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onNotification", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onKickedFromArena", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onCollectPrebattleInvites", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleJoinFailure", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAvatarObserverVehicleChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleInvitationAccepted", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onKickedFromUnitsQueue", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onLoadingMilestoneReached", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAvatarReady", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAvatarBecomeNonPlayer", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onVehicleBecomeElite", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAccountShowGUI", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onShowBattleHint", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleInvitationsError", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onTracerReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onOffersResync", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onUILoggingStarted", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onEnqueued", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleInvitesStatus", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPlatformBlueprintsConvertSaleLimits", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onEventNotificationsChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAvatarVehicleLeaveWorld", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onGuiCacheSyncCompleted", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onKickWhileLoginReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onShopResyncStarted", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "crosshairPanelInitialized", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onStatsResync", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onSightPointerEnemySpotted", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onTeamChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onKickedFromPrebattle", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onLoginQueueNumberReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPlayerEntityChanging", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattlesListReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onEnqueueFailure", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onIGRTypeChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAccountBecomeNonPlayer", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onArenaPeriodChange", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onRenewableSubscriptionStatusChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleInvitesChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onRoundFinished", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onVehicleEntityCreated", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onDossiersResync", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrbDispatcherCreated", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "isPlayerEntityChanging", 
      "type": "__builtin__.bool"
    }, 
    {
      "name": "onClientUpdated", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onCenterIsLongDisconnected", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onQueueInfoReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onDequeued", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onArenaListReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onEventsDataChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onConfigModelUpdated", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onArenaCreated", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPMLocksChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleAutoInvitesChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onWeeklyQuestsInfoChange", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onClanMembersListChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onDailyQuestsInfoChange", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onBattleResultsReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onServerReplayEntering", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onShopResync", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onShowDevelopmentInfo", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onUpdateSpecBattlesWindow", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onServerReplayExiting", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAvatarBecomePlayer", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onKickedFromQueue", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onClientSynchronize", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPeripheryRoutingGroupReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleInvitationsChanged", 
      "type": "Event.SafeEvent"
    }
  ], 
  "class": "PlayerEvents._PlayerEvents"
}

### LSAccountEquipmentController.getDiffID

- Kind: function
- Signature: (itemdID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "itemdID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/ItemsRequester.py", 
    "first_line": 63, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### LSAccountEquipmentController.getLSConsumables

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
    "filename": "last_stand/scripts/client/LSAccountEquipmentController.py", 
    "first_line": 26, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### LSAccountEquipmentController.synchronizeDicts

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "diff", 
      "cache", 
      "parentKey", 
      "changeList", 
      "defaultCacheType"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      "", 
      "<default:__builtin__.type>"
    ], 
    "filename": "scripts/client_common/shared_utils/account_helpers/diff_utils.py", 
    "first_line": 18, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### LSAccountEquipmentController.viewvalues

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
    "first_line": 296, 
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

- LSAccountEquipmentController.GUI_ITEM_TYPE — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- LSAccountEquipmentController.IConnectionManager — DECLARES_METHOD → LSAccountEquipmentController.IConnectionManager.checkClientServerVersions (Runtime class dictionary)
- LSAccountEquipmentController.IConnectionManager — DECLARES_METHOD → LSAccountEquipmentController.IConnectionManager.disconnect (Runtime class dictionary)
- LSAccountEquipmentController.IConnectionManager — DECLARES_METHOD → LSAccountEquipmentController.IConnectionManager.initiateConnection (Runtime class dictionary)
- LSAccountEquipmentController.IConnectionManager — DECLARES_METHOD → LSAccountEquipmentController.IConnectionManager.isAvailablePeriphery (Runtime class dictionary)
- LSAccountEquipmentController.IConnectionManager — DECLARES_METHOD → LSAccountEquipmentController.IConnectionManager.isConnected (Runtime class dictionary)
- LSAccountEquipmentController.IConnectionManager — DECLARES_METHOD → LSAccountEquipmentController.IConnectionManager.isDisconnected (Runtime class dictionary)
- LSAccountEquipmentController.IConnectionManager — DECLARES_METHOD → LSAccountEquipmentController.IConnectionManager.isStandalone (Runtime class dictionary)
- LSAccountEquipmentController.IConnectionManager — DECLARES_METHOD → LSAccountEquipmentController.IConnectionManager.setKickedFromServer (Runtime class dictionary)
- LSAccountEquipmentController.IConnectionManager — DECLARES_METHOD → LSAccountEquipmentController.IConnectionManager.setLastLogin (Runtime class dictionary)
- LSAccountEquipmentController.IConnectionManager — DECLARES_METHOD → LSAccountEquipmentController.IConnectionManager.setPeripheryRoutingGroup (Runtime class dictionary)
- LSAccountEquipmentController.IConnectionManager — DECLARES_METHOD → LSAccountEquipmentController.IConnectionManager.stopRetryConnection (Runtime class dictionary)
- LSAccountEquipmentController.IConnectionManager — DECLARES_PROPERTY → LSAccountEquipmentController.IConnectionManager.areaID (Runtime property descriptor)
- LSAccountEquipmentController.IConnectionManager — DECLARES_PROPERTY → LSAccountEquipmentController.IConnectionManager.availableHosts (Runtime property descriptor)
- LSAccountEquipmentController.IConnectionManager — DECLARES_PROPERTY → LSAccountEquipmentController.IConnectionManager.connectionMethod (Runtime property descriptor)
- LSAccountEquipmentController.IConnectionManager — DECLARES_PROPERTY → LSAccountEquipmentController.IConnectionManager.databaseID (Runtime property descriptor)
- LSAccountEquipmentController.IConnectionManager — DECLARES_PROPERTY → LSAccountEquipmentController.IConnectionManager.lastLoginName (Runtime property descriptor)
- LSAccountEquipmentController.IConnectionManager — DECLARES_PROPERTY → LSAccountEquipmentController.IConnectionManager.loginName (Runtime property descriptor)
- LSAccountEquipmentController.IConnectionManager — DECLARES_PROPERTY → LSAccountEquipmentController.IConnectionManager.peripheryID (Runtime property descriptor)
- LSAccountEquipmentController.IConnectionManager — DECLARES_PROPERTY → LSAccountEquipmentController.IConnectionManager.peripheryRoutingGroup (Runtime property descriptor)
- LSAccountEquipmentController.IConnectionManager — DECLARES_PROPERTY → LSAccountEquipmentController.IConnectionManager.serverUserName (Runtime property descriptor)
- LSAccountEquipmentController.IConnectionManager — DECLARES_PROPERTY → LSAccountEquipmentController.IConnectionManager.serverUserNameShort (Runtime property descriptor)
- LSAccountEquipmentController.IConnectionManager — DECLARES_PROPERTY → LSAccountEquipmentController.IConnectionManager.url (Runtime property descriptor)
- LSAccountEquipmentController.IConnectionManager — INHERITS → __builtin__.object (Runtime class __bases__)
- LSAccountEquipmentController.IItemsCache — DECLARES_METHOD → LSAccountEquipmentController.IItemsCache.fini (Runtime class dictionary)
- LSAccountEquipmentController.IItemsCache — DECLARES_METHOD → LSAccountEquipmentController.IItemsCache.init (Runtime class dictionary)
- LSAccountEquipmentController.IItemsCache — DECLARES_METHOD → LSAccountEquipmentController.IItemsCache.onDisconnected (Runtime class dictionary)
- LSAccountEquipmentController.IItemsCache — DECLARES_METHOD → LSAccountEquipmentController.IItemsCache.update (Runtime class dictionary)
- LSAccountEquipmentController.IItemsCache — DECLARES_PROPERTY → LSAccountEquipmentController.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- LSAccountEquipmentController.IItemsCache — DECLARES_PROPERTY → LSAccountEquipmentController.IItemsCache.items (Runtime property descriptor)
- LSAccountEquipmentController.IItemsCache — DECLARES_PROPERTY → LSAccountEquipmentController.IItemsCache.waitForSync (Runtime property descriptor)
- LSAccountEquipmentController.IItemsCache — INHERITS → skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- LSAccountEquipmentController.LSAccountEquipmentController — DECLARES_METHOD → LSAccountEquipmentController.LSAccountEquipmentController._LSAccountEquipmentController__devGetEqCompDescr (Runtime class dictionary)
- LSAccountEquipmentController.LSAccountEquipmentController — DECLARES_METHOD → LSAccountEquipmentController.LSAccountEquipmentController._createExtendedConsumables (Runtime class dictionary)
- LSAccountEquipmentController.LSAccountEquipmentController — DECLARES_METHOD → LSAccountEquipmentController.LSAccountEquipmentController.devSetAutoMaintenanceEnabled (Runtime class dictionary)
- LSAccountEquipmentController.LSAccountEquipmentController — DECLARES_METHOD → LSAccountEquipmentController.LSAccountEquipmentController.devSetLayout (Runtime class dictionary)
- LSAccountEquipmentController.LSAccountEquipmentController — DECLARES_METHOD → LSAccountEquipmentController.LSAccountEquipmentController.getExtConsumables (Runtime class dictionary)
- LSAccountEquipmentController.LSAccountEquipmentController — DECLARES_METHOD → LSAccountEquipmentController.LSAccountEquipmentController.getVehicleInventory (Runtime class dictionary)
- LSAccountEquipmentController.LSAccountEquipmentController — DECLARES_METHOD → LSAccountEquipmentController.LSAccountEquipmentController.getVehicleLayout (Runtime class dictionary)
- LSAccountEquipmentController.LSAccountEquipmentController — DECLARES_METHOD → LSAccountEquipmentController.LSAccountEquipmentController.getVehicleSettings (Runtime class dictionary)
- LSAccountEquipmentController.LSAccountEquipmentController — DECLARES_METHOD → LSAccountEquipmentController.LSAccountEquipmentController.isVehicleAutoEquipEnabled (Runtime class dictionary)
- LSAccountEquipmentController.LSAccountEquipmentController — DECLARES_METHOD → LSAccountEquipmentController.LSAccountEquipmentController.setAutoMaintenanceEnabled (Runtime class dictionary)
- LSAccountEquipmentController.LSAccountEquipmentController — DECLARES_METHOD → LSAccountEquipmentController.LSAccountEquipmentController.updateSelectedEquipment (Runtime class dictionary)
- LSAccountEquipmentController.LSAccountEquipmentController — DECLARES_PROPERTY → LSAccountEquipmentController.LSAccountEquipmentController.inventory (Runtime property descriptor)
- LSAccountEquipmentController.LSAccountEquipmentController — INHERITS → BigWorld.StaticScriptComponent (Runtime class __bases__)
- LSAccountEquipmentController.LSInventorySessionCache — DECLARES_METHOD → LSAccountEquipmentController.LSInventorySessionCache._LSInventorySessionCache__delCachedEquipment (Runtime class dictionary)
- LSAccountEquipmentController.LSInventorySessionCache — DECLARES_METHOD → LSAccountEquipmentController.LSInventorySessionCache._LSInventorySessionCache__deleteInstance (Runtime class dictionary)
- LSAccountEquipmentController.LSInventorySessionCache — DECLARES_METHOD → LSAccountEquipmentController.LSInventorySessionCache._onClientSynchronize (Runtime class dictionary)
- LSAccountEquipmentController.LSInventorySessionCache — DECLARES_METHOD → LSAccountEquipmentController.LSInventorySessionCache.getCachedEquipment (Runtime class dictionary)
- LSAccountEquipmentController.LSInventorySessionCache — DECLARES_METHOD → LSAccountEquipmentController.LSInventorySessionCache.init (Runtime class dictionary)
- LSAccountEquipmentController.LSInventorySessionCache — DECLARES_METHOD → LSAccountEquipmentController.LSInventorySessionCache.inventory (Runtime class dictionary)
- LSAccountEquipmentController.LSInventorySessionCache — DECLARES_METHOD → LSAccountEquipmentController.LSInventorySessionCache.vehInventoryInvalidator (Runtime class dictionary)
- LSAccountEquipmentController.LSInventorySessionCache — INHERITS → __builtin__.object (Runtime class __bases__)
- LSAccountEquipmentController._ExpendableEquipment — DECLARES_METHOD → LSAccountEquipmentController._ExpendableEquipment._createItem (Runtime class dictionary)
- LSAccountEquipmentController._ExpendableEquipment — DECLARES_METHOD → LSAccountEquipmentController._ExpendableEquipment._getItemData (Runtime class dictionary)
- LSAccountEquipmentController._ExpendableEquipment — INHERITS → gui.shared.gui_items.vehicle_equipment._Equipment (Runtime class __bases__)
- LSAccountEquipmentController._ExtConsumables — INHERITS → __builtin__.object (Runtime class __bases__)
- LSAccountEquipmentController._ExtExpendableEquipment — DECLARES_METHOD → LSAccountEquipmentController._ExtExpendableEquipment._createItem (Runtime class dictionary)
- LSAccountEquipmentController._ExtExpendableEquipment — INHERITS → gui.shared.gui_items.vehicle_equipment._ExpendableEquipment (Runtime class __bases__)
- LSAccountEquipmentController — EXPOSES_RUNTIME_INSTANCE → BWLogging.BWLogger (Instance found in module global namespace)
- LSAccountEquipmentController — EXPOSES_RUNTIME_INSTANCE → CurrentVehicle._CurrentVehicle (Instance found in module global namespace)
- LSAccountEquipmentController — EXPOSES_RUNTIME_INSTANCE → PlayerEvents._PlayerEvents (Instance found in module global namespace)
- LSAccountEquipmentController — IMPORTS → BigWorld (Runtime module namespace reference)
- LSAccountEquipmentController — IMPORTS → functools (Runtime module namespace reference)
- LSAccountEquipmentController — IMPORTS → helpers.dependency (Runtime module namespace reference)
- LSAccountEquipmentController — IMPORTS → items.vehicles (Runtime module namespace reference)
- LSAccountEquipmentController — IMPORTS → last_stand_common.last_stand_constants (Runtime module namespace reference)
- LSAccountEquipmentController — IMPORTS → last_stand_common.ls_account_commands (Runtime module namespace reference)
- LSAccountEquipmentController — IMPORTS → logging (Runtime module namespace reference)
- LSAccountEquipmentController — IMPORTS → weakref (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T13:03:46Z | runtime_introspection | Read-only REPL inventory: 70 symbols and 70 relationships.
