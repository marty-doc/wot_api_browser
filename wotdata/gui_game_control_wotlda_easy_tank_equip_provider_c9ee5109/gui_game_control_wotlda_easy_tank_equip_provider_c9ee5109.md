# gui.game_control.wotlda.easy_tank_equip_provider runtime API

- Module: gui.game_control.wotlda.easy_tank_equip_provider
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:09:07Z
- Symbols: 33
- Resources: 0

## Runtime symbols

### gui.game_control.wotlda.easy_tank_equip_provider

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "BaseOptDeviceLoadoutModel", 
    "EasyTankEquipCache", 
    "LAST_UPDATE_TIMESTAMP", 
    "Optional", 
    "SupportedWotldaLoadoutType", 
    "WotldaRequester", 
    "WotldaResponse", 
    "_EasyTankEquipProvider", 
    "_logger", 
    "absolute_import", 
    "baseOptDeviceLoadoutSchema", 
    "logging", 
    "wg_async", 
    "wg_await"
  ]
}

### gui.game_control.wotlda.easy_tank_equip_provider.BaseOptDeviceLoadoutModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_getDeviceTierArchetype", 
    "equipmentArchetype1", 
    "equipmentArchetype2", 
    "equipmentArchetype3", 
    "getDevices", 
    "linkedVehicleID", 
    "usagePercentage"
  ], 
  "bases": [
    "dict2model.models.Model"
  ]
}

### gui.game_control.wotlda.easy_tank_equip_provider.BaseOptDeviceLoadoutModel._getDeviceTierArchetype

- Kind: method
- Signature: (self, device)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.wotlda.easy_tank_equip_provider.BaseOptDeviceLoadoutModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "device"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/wotlda/loadout_model.py", 
    "first_line": 127, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.wotlda.easy_tank_equip_provider.BaseOptDeviceLoadoutModel.getDevices

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.wotlda.easy_tank_equip_provider.BaseOptDeviceLoadoutModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "getModernized"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/gui/game_control/wotlda/loadout_model.py", 
    "first_line": 118, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.wotlda.easy_tank_equip_provider.EasyTankEquipCache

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

### gui.game_control.wotlda.easy_tank_equip_provider.EasyTankEquipCache.getLoadout

- Kind: method
- Signature: (self, vehicleID, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.wotlda.easy_tank_equip_provider.EasyTankEquipCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicleID"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/wotlda/cache.py", 
    "first_line": 76, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.game_control.wotlda.easy_tank_equip_provider.LAST_UPDATE_TIMESTAMP

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.game_control.wotlda.easy_tank_equip_provider.SupportedWotldaLoadoutType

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

### gui.game_control.wotlda.easy_tank_equip_provider.WotldaRequester

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "MAX_REQUEST_RETRIES", 
    "_getLoadouts", 
    "_requestLoadouts", 
    "_webController", 
    "destroy", 
    "getEasyTankEquipLoadouts", 
    "getSubscriptionLoadouts"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.game_control.wotlda.easy_tank_equip_provider.WotldaRequester._getLoadouts

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.wotlda.easy_tank_equip_provider.WotldaRequester", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 24607, 
    "defaults": [], 
    "filename": "scripts/common/wg_async.py", 
    "first_line": 69, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.game_control.wotlda.easy_tank_equip_provider.WotldaRequester._requestLoadouts

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.wotlda.easy_tank_equip_provider.WotldaRequester", 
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

### gui.game_control.wotlda.easy_tank_equip_provider.WotldaRequester.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.wotlda.easy_tank_equip_provider.WotldaRequester", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/wotlda/requester.py", 
    "first_line": 28, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.wotlda.easy_tank_equip_provider.WotldaRequester.getEasyTankEquipLoadouts

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.wotlda.easy_tank_equip_provider.WotldaRequester", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 24607, 
    "defaults": [], 
    "filename": "scripts/common/wg_async.py", 
    "first_line": 69, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.game_control.wotlda.easy_tank_equip_provider.WotldaRequester.getSubscriptionLoadouts

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.wotlda.easy_tank_equip_provider.WotldaRequester", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 24607, 
    "defaults": [], 
    "filename": "scripts/common/wg_async.py", 
    "first_line": 69, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.game_control.wotlda.easy_tank_equip_provider.WotldaResponse

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "getData", 
    "getLoadoutsByType", 
    "getTimestamp", 
    "hasRequestFailed", 
    "isNotModified", 
    "isServiceUnavailable", 
    "isSuccess", 
    "setException"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.game_control.wotlda.easy_tank_equip_provider.WotldaResponse.getData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.wotlda.easy_tank_equip_provider.WotldaResponse", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/wotlda/response.py", 
    "first_line": 19, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.wotlda.easy_tank_equip_provider.WotldaResponse.getLoadoutsByType

- Kind: method
- Signature: (self, loadoutType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.wotlda.easy_tank_equip_provider.WotldaResponse", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "loadoutType"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/wotlda/response.py", 
    "first_line": 38, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.wotlda.easy_tank_equip_provider.WotldaResponse.getTimestamp

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.wotlda.easy_tank_equip_provider.WotldaResponse", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/wotlda/response.py", 
    "first_line": 42, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.wotlda.easy_tank_equip_provider.WotldaResponse.hasRequestFailed

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.wotlda.easy_tank_equip_provider.WotldaResponse", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/wotlda/response.py", 
    "first_line": 35, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.wotlda.easy_tank_equip_provider.WotldaResponse.isNotModified

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.wotlda.easy_tank_equip_provider.WotldaResponse", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/wotlda/response.py", 
    "first_line": 29, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.wotlda.easy_tank_equip_provider.WotldaResponse.isServiceUnavailable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.wotlda.easy_tank_equip_provider.WotldaResponse", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/wotlda/response.py", 
    "first_line": 32, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.wotlda.easy_tank_equip_provider.WotldaResponse.isSuccess

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.wotlda.easy_tank_equip_provider.WotldaResponse", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/wotlda/response.py", 
    "first_line": 26, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.wotlda.easy_tank_equip_provider.WotldaResponse.setException

- Kind: method
- Signature: (self, exception)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.wotlda.easy_tank_equip_provider.WotldaResponse", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "exception"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/wotlda/response.py", 
    "first_line": 22, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.wotlda.easy_tank_equip_provider._EasyTankEquipProvider

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "clear", 
    "getLoadoutByVehicleID", 
    "start", 
    "stop", 
    "updateCacheData"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.game_control.wotlda.easy_tank_equip_provider._EasyTankEquipProvider.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.wotlda.easy_tank_equip_provider._EasyTankEquipProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/wotlda/easy_tank_equip_provider.py", 
    "first_line": 35, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.wotlda.easy_tank_equip_provider._EasyTankEquipProvider.getLoadoutByVehicleID

- Kind: method
- Signature: (self, vehicleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.wotlda.easy_tank_equip_provider._EasyTankEquipProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicleID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/wotlda/easy_tank_equip_provider.py", 
    "first_line": 62, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.wotlda.easy_tank_equip_provider._EasyTankEquipProvider.start

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.wotlda.easy_tank_equip_provider._EasyTankEquipProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/wotlda/easy_tank_equip_provider.py", 
    "first_line": 25, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.wotlda.easy_tank_equip_provider._EasyTankEquipProvider.stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.wotlda.easy_tank_equip_provider._EasyTankEquipProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/wotlda/easy_tank_equip_provider.py", 
    "first_line": 31, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.wotlda.easy_tank_equip_provider._EasyTankEquipProvider.updateCacheData

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.wotlda.easy_tank_equip_provider._EasyTankEquipProvider", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 24607, 
    "defaults": [], 
    "filename": "scripts/common/wg_async.py", 
    "first_line": 69, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.game_control.wotlda.easy_tank_equip_provider._logger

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

### gui.game_control.wotlda.easy_tank_equip_provider.baseOptDeviceLoadoutSchema

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "class": "gui.game_control.wotlda.loadout_model.BaseOptDeviceLoadoutSchema"
}

### gui.game_control.wotlda.easy_tank_equip_provider.wg_async

- Kind: function
- Signature: (func)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "func"
    ], 
    "code_flags": 24579, 
    "defaults": [], 
    "filename": "scripts/common/wg_async.py", 
    "first_line": 50, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.wotlda.easy_tank_equip_provider.wg_await

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "future", 
      "timeout"
    ], 
    "code_flags": 24643, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/common/wg_async.py", 
    "first_line": 81, 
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

- gui.game_control.wotlda.easy_tank_equip_provider.BaseOptDeviceLoadoutModel — DECLARES_METHOD → gui.game_control.wotlda.easy_tank_equip_provider.BaseOptDeviceLoadoutModel._getDeviceTierArchetype (Runtime class dictionary)
- gui.game_control.wotlda.easy_tank_equip_provider.BaseOptDeviceLoadoutModel — DECLARES_METHOD → gui.game_control.wotlda.easy_tank_equip_provider.BaseOptDeviceLoadoutModel.getDevices (Runtime class dictionary)
- gui.game_control.wotlda.easy_tank_equip_provider.BaseOptDeviceLoadoutModel — INHERITS → dict2model.models.Model (Runtime class __bases__)
- gui.game_control.wotlda.easy_tank_equip_provider.EasyTankEquipCache — DECLARES_METHOD → gui.game_control.wotlda.easy_tank_equip_provider.EasyTankEquipCache.getLoadout (Runtime class dictionary)
- gui.game_control.wotlda.easy_tank_equip_provider.EasyTankEquipCache — INHERITS → gui.game_control.wotlda.cache.WotldaCache (Runtime class __bases__)
- gui.game_control.wotlda.easy_tank_equip_provider.SupportedWotldaLoadoutType — INHERITS → enum.Enum (Runtime class __bases__)
- gui.game_control.wotlda.easy_tank_equip_provider.WotldaRequester — DECLARES_METHOD → gui.game_control.wotlda.easy_tank_equip_provider.WotldaRequester._getLoadouts (Runtime class dictionary)
- gui.game_control.wotlda.easy_tank_equip_provider.WotldaRequester — DECLARES_METHOD → gui.game_control.wotlda.easy_tank_equip_provider.WotldaRequester._requestLoadouts (Runtime class dictionary)
- gui.game_control.wotlda.easy_tank_equip_provider.WotldaRequester — DECLARES_METHOD → gui.game_control.wotlda.easy_tank_equip_provider.WotldaRequester.destroy (Runtime class dictionary)
- gui.game_control.wotlda.easy_tank_equip_provider.WotldaRequester — DECLARES_METHOD → gui.game_control.wotlda.easy_tank_equip_provider.WotldaRequester.getEasyTankEquipLoadouts (Runtime class dictionary)
- gui.game_control.wotlda.easy_tank_equip_provider.WotldaRequester — DECLARES_METHOD → gui.game_control.wotlda.easy_tank_equip_provider.WotldaRequester.getSubscriptionLoadouts (Runtime class dictionary)
- gui.game_control.wotlda.easy_tank_equip_provider.WotldaRequester — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.game_control.wotlda.easy_tank_equip_provider.WotldaResponse — DECLARES_METHOD → gui.game_control.wotlda.easy_tank_equip_provider.WotldaResponse.getData (Runtime class dictionary)
- gui.game_control.wotlda.easy_tank_equip_provider.WotldaResponse — DECLARES_METHOD → gui.game_control.wotlda.easy_tank_equip_provider.WotldaResponse.getLoadoutsByType (Runtime class dictionary)
- gui.game_control.wotlda.easy_tank_equip_provider.WotldaResponse — DECLARES_METHOD → gui.game_control.wotlda.easy_tank_equip_provider.WotldaResponse.getTimestamp (Runtime class dictionary)
- gui.game_control.wotlda.easy_tank_equip_provider.WotldaResponse — DECLARES_METHOD → gui.game_control.wotlda.easy_tank_equip_provider.WotldaResponse.hasRequestFailed (Runtime class dictionary)
- gui.game_control.wotlda.easy_tank_equip_provider.WotldaResponse — DECLARES_METHOD → gui.game_control.wotlda.easy_tank_equip_provider.WotldaResponse.isNotModified (Runtime class dictionary)
- gui.game_control.wotlda.easy_tank_equip_provider.WotldaResponse — DECLARES_METHOD → gui.game_control.wotlda.easy_tank_equip_provider.WotldaResponse.isServiceUnavailable (Runtime class dictionary)
- gui.game_control.wotlda.easy_tank_equip_provider.WotldaResponse — DECLARES_METHOD → gui.game_control.wotlda.easy_tank_equip_provider.WotldaResponse.isSuccess (Runtime class dictionary)
- gui.game_control.wotlda.easy_tank_equip_provider.WotldaResponse — DECLARES_METHOD → gui.game_control.wotlda.easy_tank_equip_provider.WotldaResponse.setException (Runtime class dictionary)
- gui.game_control.wotlda.easy_tank_equip_provider.WotldaResponse — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.game_control.wotlda.easy_tank_equip_provider._EasyTankEquipProvider — DECLARES_METHOD → gui.game_control.wotlda.easy_tank_equip_provider._EasyTankEquipProvider.clear (Runtime class dictionary)
- gui.game_control.wotlda.easy_tank_equip_provider._EasyTankEquipProvider — DECLARES_METHOD → gui.game_control.wotlda.easy_tank_equip_provider._EasyTankEquipProvider.getLoadoutByVehicleID (Runtime class dictionary)
- gui.game_control.wotlda.easy_tank_equip_provider._EasyTankEquipProvider — DECLARES_METHOD → gui.game_control.wotlda.easy_tank_equip_provider._EasyTankEquipProvider.start (Runtime class dictionary)
- gui.game_control.wotlda.easy_tank_equip_provider._EasyTankEquipProvider — DECLARES_METHOD → gui.game_control.wotlda.easy_tank_equip_provider._EasyTankEquipProvider.stop (Runtime class dictionary)
- gui.game_control.wotlda.easy_tank_equip_provider._EasyTankEquipProvider — DECLARES_METHOD → gui.game_control.wotlda.easy_tank_equip_provider._EasyTankEquipProvider.updateCacheData (Runtime class dictionary)
- gui.game_control.wotlda.easy_tank_equip_provider._EasyTankEquipProvider — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.game_control.wotlda.easy_tank_equip_provider — EXPOSES_RUNTIME_INSTANCE → BWLogging.BWLogger (Instance found in module global namespace)
- gui.game_control.wotlda.easy_tank_equip_provider — EXPOSES_RUNTIME_INSTANCE → gui.game_control.wotlda.loadout_model.BaseOptDeviceLoadoutSchema (Instance found in module global namespace)
- gui.game_control.wotlda.easy_tank_equip_provider — IMPORTS → logging (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:09:07Z | runtime_introspection | Read-only REPL inventory: 33 symbols and 30 relationships.
