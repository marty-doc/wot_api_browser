# gui.battle_results.reusable.vehicles runtime API

- Module: gui.battle_results.reusable.vehicles
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:07:30Z
- Symbols: 45
- Resources: 0

## Runtime symbols

### gui.battle_results.reusable.vehicles

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "DEATH_REASON_ALIVE", 
    "IItemsCache", 
    "ReusableInfoFactory", 
    "VehiclesInfo", 
    "_VehicleShortInfo", 
    "_getVehiclesGenerator", 
    "defaultdict", 
    "dependency", 
    "namedtuple", 
    "shared", 
    "typing", 
    "weakref"
  ]
}

### gui.battle_results.reusable.vehicles.DEATH_REASON_ALIVE

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### gui.battle_results.reusable.vehicles.IItemsCache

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

### gui.battle_results.reusable.vehicles.IItemsCache.compatVehiclesCache

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.reusable.vehicles.IItemsCache"
}

### gui.battle_results.reusable.vehicles.IItemsCache.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.reusable.vehicles.IItemsCache", 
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

### gui.battle_results.reusable.vehicles.IItemsCache.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.reusable.vehicles.IItemsCache", 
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

### gui.battle_results.reusable.vehicles.IItemsCache.items

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.reusable.vehicles.IItemsCache"
}

### gui.battle_results.reusable.vehicles.IItemsCache.onDisconnected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.reusable.vehicles.IItemsCache", 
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

### gui.battle_results.reusable.vehicles.IItemsCache.update

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.reusable.vehicles.IItemsCache", 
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

### gui.battle_results.reusable.vehicles.IItemsCache.waitForSync

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.reusable.vehicles.IItemsCache"
}

### gui.battle_results.reusable.vehicles.ReusableInfoFactory

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 18, 
  "attribute_names": [
    "Keys", 
    "_ReusableInfoFactory__default", 
    "_ReusableInfoFactory__getForBonusType", 
    "_ReusableInfoFactory__infoForBonusType", 
    "addForBonusType", 
    "avatarInfoForBonusType", 
    "avatarsInfoForBonusType", 
    "commonInfoForBonusType", 
    "fairplayViolationForBonusType", 
    "personalInfoForBonusType", 
    "playerInfoForBonusType", 
    "playersInfoForBonusType", 
    "setDefaults", 
    "squadBonusInfoForBonusType", 
    "teamBasesInfoForBonusType", 
    "vehicleDetailedInfoForBonusType", 
    "vehicleSummarizeInfoForBonusType", 
    "vehiclesInfoForBonusType"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.battle_results.reusable.vehicles.ReusableInfoFactory._ReusableInfoFactory__getForBonusType

- Kind: method
- Signature: (cls, bonusType, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.reusable.vehicles.ReusableInfoFactory", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "bonusType", 
      "key"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_results/reusable/extension_utils.py", 
    "first_line": 83, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.reusable.vehicles.ReusableInfoFactory.addForBonusType

- Kind: method
- Signature: (cls, bonusType, key, infoCls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.reusable.vehicles.ReusableInfoFactory", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "cls", 
      "bonusType", 
      "key", 
      "infoCls"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_results/reusable/extension_utils.py", 
    "first_line": 29, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.reusable.vehicles.ReusableInfoFactory.avatarInfoForBonusType

- Kind: method
- Signature: (cls, bonusType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.reusable.vehicles.ReusableInfoFactory", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "bonusType"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_results/reusable/extension_utils.py", 
    "first_line": 43, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.reusable.vehicles.ReusableInfoFactory.avatarsInfoForBonusType

- Kind: method
- Signature: (cls, bonusType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.reusable.vehicles.ReusableInfoFactory", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "bonusType"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_results/reusable/extension_utils.py", 
    "first_line": 39, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.reusable.vehicles.ReusableInfoFactory.commonInfoForBonusType

- Kind: method
- Signature: (cls, bonusType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.reusable.vehicles.ReusableInfoFactory", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "bonusType"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_results/reusable/extension_utils.py", 
    "first_line": 35, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.reusable.vehicles.ReusableInfoFactory.fairplayViolationForBonusType

- Kind: method
- Signature: (cls, bonusType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.reusable.vehicles.ReusableInfoFactory", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "bonusType"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_results/reusable/extension_utils.py", 
    "first_line": 75, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.reusable.vehicles.ReusableInfoFactory.personalInfoForBonusType

- Kind: method
- Signature: (cls, bonusType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.reusable.vehicles.ReusableInfoFactory", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "bonusType"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_results/reusable/extension_utils.py", 
    "first_line": 47, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.reusable.vehicles.ReusableInfoFactory.playerInfoForBonusType

- Kind: method
- Signature: (cls, bonusType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.reusable.vehicles.ReusableInfoFactory", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "bonusType"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_results/reusable/extension_utils.py", 
    "first_line": 51, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.reusable.vehicles.ReusableInfoFactory.playersInfoForBonusType

- Kind: method
- Signature: (cls, bonusType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.reusable.vehicles.ReusableInfoFactory", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "bonusType"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_results/reusable/extension_utils.py", 
    "first_line": 55, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.reusable.vehicles.ReusableInfoFactory.setDefaults

- Kind: method
- Signature: (cls, defaults)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.reusable.vehicles.ReusableInfoFactory", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "defaults"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_results/reusable/extension_utils.py", 
    "first_line": 23, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.reusable.vehicles.ReusableInfoFactory.squadBonusInfoForBonusType

- Kind: method
- Signature: (cls, bonusType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.reusable.vehicles.ReusableInfoFactory", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "bonusType"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_results/reusable/extension_utils.py", 
    "first_line": 79, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.reusable.vehicles.ReusableInfoFactory.teamBasesInfoForBonusType

- Kind: method
- Signature: (cls, bonusType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.reusable.vehicles.ReusableInfoFactory", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "bonusType"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_results/reusable/extension_utils.py", 
    "first_line": 59, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.reusable.vehicles.ReusableInfoFactory.vehicleDetailedInfoForBonusType

- Kind: method
- Signature: (cls, bonusType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.reusable.vehicles.ReusableInfoFactory", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "bonusType"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_results/reusable/extension_utils.py", 
    "first_line": 63, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.reusable.vehicles.ReusableInfoFactory.vehicleSummarizeInfoForBonusType

- Kind: method
- Signature: (cls, bonusType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.reusable.vehicles.ReusableInfoFactory", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "bonusType"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_results/reusable/extension_utils.py", 
    "first_line": 67, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.reusable.vehicles.ReusableInfoFactory.vehiclesInfoForBonusType

- Kind: method
- Signature: (cls, bonusType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.reusable.vehicles.ReusableInfoFactory", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "bonusType"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_results/reusable/extension_utils.py", 
    "first_line": 71, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.reusable.vehicles.VehiclesInfo

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "_VehiclesInfo__accountToVehicleID", 
    "_VehiclesInfo__bonusType", 
    "_VehiclesInfo__details", 
    "_VehiclesInfo__getVehicleSummarize", 
    "_VehiclesInfo__vehicleToAccountID", 
    "_VehiclesInfo__vehicles", 
    "getAIBotVehicleSummarizeInfo", 
    "getAccountDBID", 
    "getVehicleID", 
    "getVehicleInfo", 
    "getVehicleSummarizeInfo", 
    "itemsCache"
  ], 
  "bases": [
    "gui.battle_results.reusable.shared.UnpackedInfo"
  ]
}

### gui.battle_results.reusable.vehicles.VehiclesInfo._VehiclesInfo__getVehicleSummarize

- Kind: method
- Signature: (self, vehicleID, player, result)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.reusable.vehicles.VehiclesInfo", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "vehicleID", 
      "player", 
      "result"
    ], 
    "code_flags": 3, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_results/reusable/vehicles.py", 
    "first_line": 158, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.reusable.vehicles.VehiclesInfo.getAIBotVehicleSummarizeInfo

- Kind: method
- Signature: (self, vehicleID, player, result)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.reusable.vehicles.VehiclesInfo", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "vehicleID", 
      "player", 
      "result"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_results/reusable/vehicles.py", 
    "first_line": 148, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.reusable.vehicles.VehiclesInfo.getAccountDBID

- Kind: method
- Signature: (self, vehicleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.reusable.vehicles.VehiclesInfo", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicleID"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_results/reusable/vehicles.py", 
    "first_line": 94, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.reusable.vehicles.VehiclesInfo.getVehicleID

- Kind: method
- Signature: (self, accountDBID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.reusable.vehicles.VehiclesInfo", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "accountDBID"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_results/reusable/vehicles.py", 
    "first_line": 107, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.reusable.vehicles.VehiclesInfo.getVehicleInfo

- Kind: method
- Signature: (self, vehicleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.reusable.vehicles.VehiclesInfo", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicleID"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_results/reusable/vehicles.py", 
    "first_line": 119, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.reusable.vehicles.VehiclesInfo.getVehicleSummarizeInfo

- Kind: method
- Signature: (self, player, result)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.reusable.vehicles.VehiclesInfo", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "player", 
      "result"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_results/reusable/vehicles.py", 
    "first_line": 132, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.reusable.vehicles._VehicleShortInfo

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

_ShortVehicleInfo(intCD, team, accountDBID, deathReason, isTeamKiller)

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "accountDBID", 
    "deathReason", 
    "intCD", 
    "isTeamKiller", 
    "team"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

### gui.battle_results.reusable.vehicles._VehicleShortInfo._asdict

- Kind: method
- Signature: (t)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.reusable.vehicles._VehicleShortInfo", 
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

### gui.battle_results.reusable.vehicles._VehicleShortInfo._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new _ShortVehicleInfo object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "gui.battle_results.reusable.vehicles._VehicleShortInfo", 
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

### gui.battle_results.reusable.vehicles._VehicleShortInfo._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new _ShortVehicleInfo object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "gui.battle_results.reusable.vehicles._VehicleShortInfo", 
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

### gui.battle_results.reusable.vehicles._VehicleShortInfo.accountDBID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 2

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.reusable.vehicles._VehicleShortInfo"
}

### gui.battle_results.reusable.vehicles._VehicleShortInfo.deathReason

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 3

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.reusable.vehicles._VehicleShortInfo"
}

### gui.battle_results.reusable.vehicles._VehicleShortInfo.intCD

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 0

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.reusable.vehicles._VehicleShortInfo"
}

### gui.battle_results.reusable.vehicles._VehicleShortInfo.isTeamKiller

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 4

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.reusable.vehicles._VehicleShortInfo"
}

### gui.battle_results.reusable.vehicles._VehicleShortInfo.team

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 1

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.reusable.vehicles._VehicleShortInfo"
}

### gui.battle_results.reusable.vehicles._getVehiclesGenerator

- Kind: function
- Signature: (vehicles)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "vehicles"
    ], 
    "code_flags": 99, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_results/reusable/vehicles.py", 
    "first_line": 24, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.reusable.vehicles.defaultdict

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

defaultdict(default_factory[, ...]) --> dict with default factory

The default factory is called without arguments to produce
a new value when a key is not present, in __getitem__ only.
A defaultdict compares equal to a dict with the same items.
All remaining arguments are treated the same as if they were
passed to the dict constructor, including keyword arguments.


Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "copy", 
    "default_factory"
  ], 
  "bases": [
    "__builtin__.dict"
  ]
}

### gui.battle_results.reusable.vehicles.namedtuple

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
    "filename": "scripts/common/BWAutoImport.py", 
    "first_line": 353, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- gui.battle_results.reusable.vehicles.IItemsCache — DECLARES_METHOD → gui.battle_results.reusable.vehicles.IItemsCache.fini (Runtime class dictionary)
- gui.battle_results.reusable.vehicles.IItemsCache — DECLARES_METHOD → gui.battle_results.reusable.vehicles.IItemsCache.init (Runtime class dictionary)
- gui.battle_results.reusable.vehicles.IItemsCache — DECLARES_METHOD → gui.battle_results.reusable.vehicles.IItemsCache.onDisconnected (Runtime class dictionary)
- gui.battle_results.reusable.vehicles.IItemsCache — DECLARES_METHOD → gui.battle_results.reusable.vehicles.IItemsCache.update (Runtime class dictionary)
- gui.battle_results.reusable.vehicles.IItemsCache — DECLARES_PROPERTY → gui.battle_results.reusable.vehicles.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- gui.battle_results.reusable.vehicles.IItemsCache — DECLARES_PROPERTY → gui.battle_results.reusable.vehicles.IItemsCache.items (Runtime property descriptor)
- gui.battle_results.reusable.vehicles.IItemsCache — DECLARES_PROPERTY → gui.battle_results.reusable.vehicles.IItemsCache.waitForSync (Runtime property descriptor)
- gui.battle_results.reusable.vehicles.IItemsCache — INHERITS → skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- gui.battle_results.reusable.vehicles.ReusableInfoFactory — DECLARES_METHOD → gui.battle_results.reusable.vehicles.ReusableInfoFactory._ReusableInfoFactory__getForBonusType (Runtime class dictionary)
- gui.battle_results.reusable.vehicles.ReusableInfoFactory — DECLARES_METHOD → gui.battle_results.reusable.vehicles.ReusableInfoFactory.addForBonusType (Runtime class dictionary)
- gui.battle_results.reusable.vehicles.ReusableInfoFactory — DECLARES_METHOD → gui.battle_results.reusable.vehicles.ReusableInfoFactory.avatarInfoForBonusType (Runtime class dictionary)
- gui.battle_results.reusable.vehicles.ReusableInfoFactory — DECLARES_METHOD → gui.battle_results.reusable.vehicles.ReusableInfoFactory.avatarsInfoForBonusType (Runtime class dictionary)
- gui.battle_results.reusable.vehicles.ReusableInfoFactory — DECLARES_METHOD → gui.battle_results.reusable.vehicles.ReusableInfoFactory.commonInfoForBonusType (Runtime class dictionary)
- gui.battle_results.reusable.vehicles.ReusableInfoFactory — DECLARES_METHOD → gui.battle_results.reusable.vehicles.ReusableInfoFactory.fairplayViolationForBonusType (Runtime class dictionary)
- gui.battle_results.reusable.vehicles.ReusableInfoFactory — DECLARES_METHOD → gui.battle_results.reusable.vehicles.ReusableInfoFactory.personalInfoForBonusType (Runtime class dictionary)
- gui.battle_results.reusable.vehicles.ReusableInfoFactory — DECLARES_METHOD → gui.battle_results.reusable.vehicles.ReusableInfoFactory.playerInfoForBonusType (Runtime class dictionary)
- gui.battle_results.reusable.vehicles.ReusableInfoFactory — DECLARES_METHOD → gui.battle_results.reusable.vehicles.ReusableInfoFactory.playersInfoForBonusType (Runtime class dictionary)
- gui.battle_results.reusable.vehicles.ReusableInfoFactory — DECLARES_METHOD → gui.battle_results.reusable.vehicles.ReusableInfoFactory.setDefaults (Runtime class dictionary)
- gui.battle_results.reusable.vehicles.ReusableInfoFactory — DECLARES_METHOD → gui.battle_results.reusable.vehicles.ReusableInfoFactory.squadBonusInfoForBonusType (Runtime class dictionary)
- gui.battle_results.reusable.vehicles.ReusableInfoFactory — DECLARES_METHOD → gui.battle_results.reusable.vehicles.ReusableInfoFactory.teamBasesInfoForBonusType (Runtime class dictionary)
- gui.battle_results.reusable.vehicles.ReusableInfoFactory — DECLARES_METHOD → gui.battle_results.reusable.vehicles.ReusableInfoFactory.vehicleDetailedInfoForBonusType (Runtime class dictionary)
- gui.battle_results.reusable.vehicles.ReusableInfoFactory — DECLARES_METHOD → gui.battle_results.reusable.vehicles.ReusableInfoFactory.vehicleSummarizeInfoForBonusType (Runtime class dictionary)
- gui.battle_results.reusable.vehicles.ReusableInfoFactory — DECLARES_METHOD → gui.battle_results.reusable.vehicles.ReusableInfoFactory.vehiclesInfoForBonusType (Runtime class dictionary)
- gui.battle_results.reusable.vehicles.ReusableInfoFactory — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.battle_results.reusable.vehicles.VehiclesInfo — DECLARES_METHOD → gui.battle_results.reusable.vehicles.VehiclesInfo._VehiclesInfo__getVehicleSummarize (Runtime class dictionary)
- gui.battle_results.reusable.vehicles.VehiclesInfo — DECLARES_METHOD → gui.battle_results.reusable.vehicles.VehiclesInfo.getAIBotVehicleSummarizeInfo (Runtime class dictionary)
- gui.battle_results.reusable.vehicles.VehiclesInfo — DECLARES_METHOD → gui.battle_results.reusable.vehicles.VehiclesInfo.getAccountDBID (Runtime class dictionary)
- gui.battle_results.reusable.vehicles.VehiclesInfo — DECLARES_METHOD → gui.battle_results.reusable.vehicles.VehiclesInfo.getVehicleID (Runtime class dictionary)
- gui.battle_results.reusable.vehicles.VehiclesInfo — DECLARES_METHOD → gui.battle_results.reusable.vehicles.VehiclesInfo.getVehicleInfo (Runtime class dictionary)
- gui.battle_results.reusable.vehicles.VehiclesInfo — DECLARES_METHOD → gui.battle_results.reusable.vehicles.VehiclesInfo.getVehicleSummarizeInfo (Runtime class dictionary)
- gui.battle_results.reusable.vehicles.VehiclesInfo — INHERITS → gui.battle_results.reusable.shared.UnpackedInfo (Runtime class __bases__)
- gui.battle_results.reusable.vehicles._VehicleShortInfo — DECLARES_METHOD → gui.battle_results.reusable.vehicles._VehicleShortInfo._asdict (Runtime class dictionary)
- gui.battle_results.reusable.vehicles._VehicleShortInfo — DECLARES_METHOD → gui.battle_results.reusable.vehicles._VehicleShortInfo._make (Runtime class dictionary)
- gui.battle_results.reusable.vehicles._VehicleShortInfo — DECLARES_METHOD → gui.battle_results.reusable.vehicles._VehicleShortInfo._replace (Runtime class dictionary)
- gui.battle_results.reusable.vehicles._VehicleShortInfo — DECLARES_PROPERTY → gui.battle_results.reusable.vehicles._VehicleShortInfo.accountDBID (Runtime property descriptor)
- gui.battle_results.reusable.vehicles._VehicleShortInfo — DECLARES_PROPERTY → gui.battle_results.reusable.vehicles._VehicleShortInfo.deathReason (Runtime property descriptor)
- gui.battle_results.reusable.vehicles._VehicleShortInfo — DECLARES_PROPERTY → gui.battle_results.reusable.vehicles._VehicleShortInfo.intCD (Runtime property descriptor)
- gui.battle_results.reusable.vehicles._VehicleShortInfo — DECLARES_PROPERTY → gui.battle_results.reusable.vehicles._VehicleShortInfo.isTeamKiller (Runtime property descriptor)
- gui.battle_results.reusable.vehicles._VehicleShortInfo — DECLARES_PROPERTY → gui.battle_results.reusable.vehicles._VehicleShortInfo.team (Runtime property descriptor)
- gui.battle_results.reusable.vehicles._VehicleShortInfo — INHERITS → __builtin__.tuple (Runtime class __bases__)
- gui.battle_results.reusable.vehicles.defaultdict — INHERITS → __builtin__.dict (Runtime class __bases__)
- gui.battle_results.reusable.vehicles — IMPORTS → gui.battle_results.reusable.shared (Runtime module namespace reference)
- gui.battle_results.reusable.vehicles — IMPORTS → helpers.dependency (Runtime module namespace reference)
- gui.battle_results.reusable.vehicles — IMPORTS → typing (Runtime module namespace reference)
- gui.battle_results.reusable.vehicles — IMPORTS → weakref (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:07:30Z | runtime_introspection | Read-only REPL inventory: 45 symbols and 45 relationships.
