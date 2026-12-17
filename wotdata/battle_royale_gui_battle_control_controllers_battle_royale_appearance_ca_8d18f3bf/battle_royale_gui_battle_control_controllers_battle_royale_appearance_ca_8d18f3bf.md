# battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl runtime API

- Module: battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T11:48:58Z
- Symbols: 123
- Resources: 0

## Runtime symbols

### battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "BattleRoyaleAppearanceCacheController", 
    "BigWorld", 
    "DefaultAppearanceCacheController", 
    "VehicleDescriptor", 
    "absolute_import", 
    "getWholeVehModels"
  ]
}

### battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.BattleRoyaleAppearanceCacheController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "EQUIPMENT_VEHICLES", 
    "FORCED_CACHED_VEHICLES", 
    "_precacheExtraResources", 
    "arenaLoadCompleted"
  ], 
  "bases": [
    "gui.battle_control.controllers.appearance_cache_ctrls.default_appearance_cache_ctrl.DefaultAppearanceCacheController"
  ]
}

### battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.BattleRoyaleAppearanceCacheController._precacheExtraResources

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.BattleRoyaleAppearanceCacheController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/battle_control/controllers/battle_royale_appearance_cache_ctrl.py", 
    "first_line": 27, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.BattleRoyaleAppearanceCacheController.arenaLoadCompleted

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.BattleRoyaleAppearanceCacheController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/battle_control/controllers/battle_royale_appearance_cache_ctrl.py", 
    "first_line": 23, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.DefaultAppearanceCacheController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 18, 
  "attribute_names": [
    "_DefaultAppearanceCacheController__cacheVehicle", 
    "_addListeners", 
    "_appearanceCache", 
    "_cacheAllVehicles", 
    "_cachePlayerGroupVehicles", 
    "_onPlayerGroupsUpdated", 
    "_precache", 
    "_removeListeners", 
    "_setCacheAppearanceFunc", 
    "addVehicleInfo", 
    "arenaLoadCompleted", 
    "getAppearance", 
    "getControllerID", 
    "invalidateVehiclesInfo", 
    "reloadAppearance", 
    "startControl", 
    "stopControl", 
    "updateVehiclesInfo"
  ], 
  "bases": [
    "gui.battle_control.arena_info.interfaces.IAppearanceCacheController"
  ]
}

### battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.DefaultAppearanceCacheController._DefaultAppearanceCacheController__cacheVehicle

- Kind: method
- Signature: (self, vId, vInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.DefaultAppearanceCacheController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "vId", 
      "vInfo"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/appearance_cache_ctrls/default_appearance_cache_ctrl.py", 
    "first_line": 155, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.DefaultAppearanceCacheController._addListeners

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.DefaultAppearanceCacheController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/appearance_cache_ctrls/default_appearance_cache_ctrl.py", 
    "first_line": 75, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.DefaultAppearanceCacheController._cacheAllVehicles

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.DefaultAppearanceCacheController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "vehiclesInfo", 
      "_"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/battle_control/controllers/appearance_cache_ctrls/default_appearance_cache_ctrl.py", 
    "first_line": 96, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.DefaultAppearanceCacheController._cachePlayerGroupVehicles

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.DefaultAppearanceCacheController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "vehiclesInfo", 
      "groupIDs"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/battle_control/controllers/appearance_cache_ctrls/default_appearance_cache_ctrl.py", 
    "first_line": 106, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.DefaultAppearanceCacheController._onPlayerGroupsUpdated

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.DefaultAppearanceCacheController", 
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

### battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.DefaultAppearanceCacheController._precache

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.DefaultAppearanceCacheController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "vehiclesInfo", 
      "groupIDs"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/battle_control/controllers/appearance_cache_ctrls/default_appearance_cache_ctrl.py", 
    "first_line": 89, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.DefaultAppearanceCacheController._removeListeners

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.DefaultAppearanceCacheController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/appearance_cache_ctrls/default_appearance_cache_ctrl.py", 
    "first_line": 79, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.DefaultAppearanceCacheController._setCacheAppearanceFunc

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.DefaultAppearanceCacheController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/appearance_cache_ctrls/default_appearance_cache_ctrl.py", 
    "first_line": 83, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.DefaultAppearanceCacheController.addVehicleInfo

- Kind: method
- Signature: (self, vo, arenaDP)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.DefaultAppearanceCacheController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "vo", 
      "arenaDP"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/appearance_cache_ctrls/default_appearance_cache_ctrl.py", 
    "first_line": 55, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.DefaultAppearanceCacheController.arenaLoadCompleted

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.DefaultAppearanceCacheController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/appearance_cache_ctrls/default_appearance_cache_ctrl.py", 
    "first_line": 49, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.DefaultAppearanceCacheController.getAppearance

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.DefaultAppearanceCacheController", 
  "signature_details": {
    "arg_count": 6, 
    "argument_names": [
      "self", 
      "vId", 
      "vInfo", 
      "callback", 
      "strCD", 
      "needLoad"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      "", 
      "True"
    ], 
    "filename": "scripts/client/gui/battle_control/controllers/appearance_cache_ctrls/default_appearance_cache_ctrl.py", 
    "first_line": 63, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.DefaultAppearanceCacheController.getControllerID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.DefaultAppearanceCacheController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/appearance_cache_ctrls/default_appearance_cache_ctrl.py", 
    "first_line": 32, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.DefaultAppearanceCacheController.invalidateVehiclesInfo

- Kind: method
- Signature: (self, arenaDP)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.DefaultAppearanceCacheController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "arenaDP"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/appearance_cache_ctrls/default_appearance_cache_ctrl.py", 
    "first_line": 128, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.DefaultAppearanceCacheController.reloadAppearance

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.DefaultAppearanceCacheController", 
  "signature_details": {
    "arg_count": 6, 
    "argument_names": [
      "self", 
      "vId", 
      "vInfo", 
      "callback", 
      "strCD", 
      "oldStrCD"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      "", 
      ""
    ], 
    "filename": "scripts/client/gui/battle_control/controllers/appearance_cache_ctrls/default_appearance_cache_ctrl.py", 
    "first_line": 66, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.DefaultAppearanceCacheController.startControl

- Kind: method
- Signature: (self, battleCtx, arenaVisitor)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.DefaultAppearanceCacheController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "battleCtx", 
      "arenaVisitor"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/appearance_cache_ctrls/default_appearance_cache_ctrl.py", 
    "first_line": 35, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.DefaultAppearanceCacheController.stopControl

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.DefaultAppearanceCacheController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/appearance_cache_ctrls/default_appearance_cache_ctrl.py", 
    "first_line": 41, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.DefaultAppearanceCacheController.updateVehiclesInfo

- Kind: method
- Signature: (self, updated, arenaDP)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.DefaultAppearanceCacheController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "updated", 
      "arenaDP"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/appearance_cache_ctrls/default_appearance_cache_ctrl.py", 
    "first_line": 59, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.VehicleDescriptor

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 138, 
  "attribute_names": [
    "_VehicleDescriptor__activeGunShotIdx", 
    "_VehicleDescriptor__activeGunShotPosition", 
    "_VehicleDescriptor__activeTurretPos", 
    "_VehicleDescriptor__applyExternalData", 
    "_VehicleDescriptor__boundingRadius", 
    "_VehicleDescriptor__checkCompatibilityWithOptDevices", 
    "_VehicleDescriptor__computeWeight", 
    "_VehicleDescriptor__getChassisEffectNames", 
    "_VehicleDescriptor__getExtDataValue", 
    "_VehicleDescriptor__getIsHullAimingAvailable", 
    "_VehicleDescriptor__get_boundingRadius", 
    "_VehicleDescriptor__initFromCompactDescr", 
    "_VehicleDescriptor__installGun", 
    "_VehicleDescriptor__recoveryOriginalComponents", 
    "_VehicleDescriptor__selectBestHull", 
    "_VehicleDescriptor__selectTurretForGun", 
    "_VehicleDescriptor__setHullAndCall", 
    "_VehicleDescriptor__set_activeGunShotIndex", 
    "_VehicleDescriptor__set_activeGunShotPosition", 
    "_VehicleDescriptor__set_activeTurretPos", 
    "_VehicleDescriptor__updateAttributes", 
    "_customRoleSlotTypeId", 
    "_defaultMaxHealth", 
    "_maxHealth", 
    "_modifications", 
    "_optDevSlotsMap", 
    "_rebuildOptDevSlotsMap", 
    "_updateSupplySlots", 
    "activeGunShotIndex", 
    "activeGunShotPosition", 
    "activeTurretPosition", 
    "applyDescrModifyAttrs", 
    "applyModificationsAttrs", 
    "applyOptDevFactorsForAspect", 
    "applyOptionalDevicesMiscAttrs", 
    "battleModifiers", 
    "boundingRadius", 
    "camouflages", 
    "chassis", 
    "chassisCfg", 
    "clipReloadExtraName", 
    "computeBaseInvisibility", 
    "customRoleSlotTypeId", 
    "defaultMaxHealth", 
    "descrModifyAttrsApplied", 
    "engine", 
    "enhancements", 
    "extras", 
    "extrasDict", 
    "fuelTank", 
    "getComponentsByType", 
    "getCost", 
    "getDevices", 
    "getHitTesterManagers", 
    "getMaxRepairCost", 
    "getModificationsFilter", 
    "getOptDevSupplySlot", 
    "getPostProgressionDynAttrs", 
    "getPostProgressionModifications", 
    "getShot", 
    "getSlotPrefabs", 
    "gun", 
    "gunInstallations", 
    "gunReloadExtraName", 
    "hasAutoSiegeMode", 
    "hasBurnout", 
    "hasBurst", 
    "hasCharge", 
    "hasDualAccuracy", 
    "hasHydraulicChassis", 
    "hasRocketAcceleration", 
    "hasSiegeMode", 
    "hasSpeedometer", 
    "hasStagedJetBoosters", 
    "hasTag", 
    "hasTurboshaftEngine", 
    "hasWheeledDash", 
    "hull", 
    "installComponent", 
    "installCustomRoleSlot", 
    "installEnhancements", 
    "installModifications", 
    "installOptDevsSequence", 
    "installOptionalDevice", 
    "installTurret", 
    "isAutoShootGunVehicle", 
    "isDualgunVehicle", 
    "isHullAimingAvailable", 
    "isPitchHullAimingAvailable", 
    "isTrackWithinTrack", 
    "isTwinGunVehicle", 
    "isUnlimitedClipVehicle", 
    "isWheeledOnMoveRotation", 
    "isWheeledOnSpotRotation", 
    "isWheeledVehicle", 
    "isYawHullAimingAvailable", 
    "iterOptDevsWithSlots", 
    "keepPrereqs", 
    "level", 
    "makeCompactDescr", 
    "maxHealth", 
    "maxHullAimingPitch", 
    "mayInstallComponent", 
    "mayInstallOptDevsSequence", 
    "mayInstallOptionalDevice", 
    "mayInstallTurret", 
    "maySwapOptionalDevice", 
    "mechanicsParams", 
    "minHullAimingPitch", 
    "miscAttrs", 
    "modifications", 
    "name", 
    "objectSlots", 
    "observerPosOnChassis", 
    "observerPosOnTurret", 
    "onSiegeStateChanged", 
    "optionalDevices", 
    "physics", 
    "playerEmblems", 
    "playerInscriptions", 
    "prerequisites", 
    "radio", 
    "rebuildAttrs", 
    "removeOptionalDevice", 
    "role", 
    "rollingFriction", 
    "setCamouflage", 
    "setPlayerEmblem", 
    "setPlayerInscription", 
    "shootExtraName", 
    "shot", 
    "supplySlots", 
    "swapOptionalDevice", 
    "turret", 
    "turrets", 
    "type", 
    "visibilityCheckPoints", 
    "xphysics"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.VehicleDescriptor._VehicleDescriptor__applyExternalData

- Kind: method
- Signature: (self, extData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.VehicleDescriptor", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "extData"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/items/vehicles.py", 
    "first_line": 1159, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.VehicleDescriptor._VehicleDescriptor__checkCompatibilityWithOptDevices

- Kind: method
- Signature: (self, optDevicesLayouts)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.VehicleDescriptor", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "optDevicesLayouts"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/items/vehicles.py", 
    "first_line": 2217, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.VehicleDescriptor._VehicleDescriptor__computeWeight

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.VehicleDescriptor", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/items/vehicles.py", 
    "first_line": 2464, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.VehicleDescriptor._VehicleDescriptor__getChassisEffectNames

- Kind: method
- Signature: (self, effectGroup)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.VehicleDescriptor", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "effectGroup"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/items/vehicles.py", 
    "first_line": 2245, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.VehicleDescriptor._VehicleDescriptor__getExtDataValue

- Kind: method
- Signature: (self, extData, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.VehicleDescriptor", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "extData", 
      "key"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/items/vehicles.py", 
    "first_line": 2806, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.VehicleDescriptor._VehicleDescriptor__getIsHullAimingAvailable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.VehicleDescriptor", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/items/vehicles.py", 
    "first_line": 1109, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.VehicleDescriptor._VehicleDescriptor__get_boundingRadius

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.VehicleDescriptor", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/items/vehicles.py", 
    "first_line": 1121, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.VehicleDescriptor._VehicleDescriptor__initFromCompactDescr

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.VehicleDescriptor", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "compactDescr", 
      "vehMode", 
      "vehType"
    ], 
    "code_flags": 24643, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/common/items/vehicles.py", 
    "first_line": 2304, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.VehicleDescriptor._VehicleDescriptor__installGun

- Kind: method
- Signature: (self, gunID, turretPositionIdx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.VehicleDescriptor", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "gunID", 
      "turretPositionIdx"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/items/vehicles.py", 
    "first_line": 2256, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.VehicleDescriptor._VehicleDescriptor__recoveryOriginalComponents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.VehicleDescriptor", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/items/vehicles.py", 
    "first_line": 2441, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.VehicleDescriptor._VehicleDescriptor__selectBestHull

- Kind: method
- Signature: (self, turrets, chassis)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.VehicleDescriptor", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "turrets", 
      "chassis"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/items/vehicles.py", 
    "first_line": 2279, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.VehicleDescriptor._VehicleDescriptor__selectTurretForGun

- Kind: method
- Signature: (self, gunID, turretPositionIdx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.VehicleDescriptor", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "gunID", 
      "turretPositionIdx"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/items/vehicles.py", 
    "first_line": 2285, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.VehicleDescriptor._VehicleDescriptor__setHullAndCall

- Kind: method
- Signature: (self, hullDescr, callable)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.VehicleDescriptor", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "hullDescr", 
      "callable"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/items/vehicles.py", 
    "first_line": 2299, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.VehicleDescriptor._VehicleDescriptor__set_activeGunShotIndex

- Kind: method
- Signature: (self, shotIndex)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.VehicleDescriptor", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "shotIndex"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/items/vehicles.py", 
    "first_line": 1038, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.VehicleDescriptor._VehicleDescriptor__set_activeGunShotPosition

- Kind: method
- Signature: (self, gunShotPos)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.VehicleDescriptor", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "gunShotPos"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/items/vehicles.py", 
    "first_line": 1046, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.VehicleDescriptor._VehicleDescriptor__set_activeTurretPos

- Kind: method
- Signature: (self, turretPosition)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.VehicleDescriptor", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "turretPosition"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/items/vehicles.py", 
    "first_line": 1021, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.VehicleDescriptor._VehicleDescriptor__updateAttributes

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.VehicleDescriptor", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "onAnyApp", 
      "updateDescrAttrs"
    ], 
    "code_flags": 24579, 
    "defaults": [
      "False", 
      "True"
    ], 
    "filename": "scripts/common/items/vehicles.py", 
    "first_line": 2561, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.VehicleDescriptor._rebuildOptDevSlotsMap

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.VehicleDescriptor", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/items/vehicles.py", 
    "first_line": 1725, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.VehicleDescriptor._updateSupplySlots

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.VehicleDescriptor", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/items/vehicles.py", 
    "first_line": 1736, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.VehicleDescriptor.activeGunShotIndex

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.VehicleDescriptor"
}

### battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.VehicleDescriptor.activeGunShotPosition

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.VehicleDescriptor"
}

### battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.VehicleDescriptor.activeTurretPosition

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.VehicleDescriptor"
}

### battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.VehicleDescriptor.applyDescrModifyAttrs

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.VehicleDescriptor", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/items/vehicles.py", 
    "first_line": 2488, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.VehicleDescriptor.applyModificationsAttrs

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.VehicleDescriptor", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/items/vehicles.py", 
    "first_line": 2505, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.VehicleDescriptor.applyOptDevFactorsForAspect

- Kind: method
- Signature: (self, factors, aspect)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.VehicleDescriptor", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "factors", 
      "aspect"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/items/vehicles.py", 
    "first_line": 2500, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.VehicleDescriptor.applyOptionalDevicesMiscAttrs

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.VehicleDescriptor", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/items/vehicles.py", 
    "first_line": 2483, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.VehicleDescriptor.boundingRadius

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.VehicleDescriptor"
}

### battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.VehicleDescriptor.chassisCfg

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.VehicleDescriptor"
}

### battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.VehicleDescriptor.clipReloadExtraName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.VehicleDescriptor"
}

### battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.VehicleDescriptor.computeBaseInvisibility

- Kind: method
- Signature: (self, crewFactor, camouflageId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.VehicleDescriptor", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "crewFactor", 
      "camouflageId"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/items/vehicles.py", 
    "first_line": 2198, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.VehicleDescriptor.customRoleSlotTypeId

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.VehicleDescriptor"
}

### battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.VehicleDescriptor.defaultMaxHealth

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.VehicleDescriptor"
}

### battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.VehicleDescriptor.getComponentsByType

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.VehicleDescriptor", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "itemTypeName", 
      "positionIndex"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "0"
    ], 
    "filename": "scripts/common/items/vehicles.py", 
    "first_line": 1328, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.VehicleDescriptor.getCost

- Kind: method
- Signature: (self, itemPrices)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.VehicleDescriptor", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "itemPrices"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/items/vehicles.py", 
    "first_line": 1877, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.VehicleDescriptor.getDevices

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.VehicleDescriptor", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/items/vehicles.py", 
    "first_line": 1954, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.VehicleDescriptor.getHitTesterManagers

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.VehicleDescriptor", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/items/vehicles.py", 
    "first_line": 1988, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.VehicleDescriptor.getMaxRepairCost

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.VehicleDescriptor", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/items/vehicles.py", 
    "first_line": 1924, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.VehicleDescriptor.getModificationsFilter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.VehicleDescriptor", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/items/vehicles.py", 
    "first_line": 2510, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.VehicleDescriptor.getOptDevSupplySlot

- Kind: method
- Signature: (self, optDevCompDescr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.VehicleDescriptor", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "optDevCompDescr"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/items/vehicles.py", 
    "first_line": 1733, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.VehicleDescriptor.getPostProgressionDynAttrs

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.VehicleDescriptor", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/items/vehicles.py", 
    "first_line": 2523, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.VehicleDescriptor.getPostProgressionModifications

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.VehicleDescriptor", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24579, 
    "defaults": [], 
    "filename": "scripts/common/items/vehicles.py", 
    "first_line": 2518, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.VehicleDescriptor.getShot

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.VehicleDescriptor", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "shotIdx"
    ], 
    "code_flags": 24643, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/common/items/vehicles.py", 
    "first_line": 997, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.VehicleDescriptor.getSlotPrefabs

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.VehicleDescriptor", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "outfit", 
      "styleName"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "scripts/common/items/vehicles.py", 
    "first_line": 1000, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.VehicleDescriptor.gunReloadExtraName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.VehicleDescriptor"
}

### battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.VehicleDescriptor.hasAutoSiegeMode

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.VehicleDescriptor"
}

### battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.VehicleDescriptor.hasBurnout

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.VehicleDescriptor"
}

### battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.VehicleDescriptor.hasBurst

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.VehicleDescriptor"
}

### battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.VehicleDescriptor.hasCharge

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.VehicleDescriptor"
}

### battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.VehicleDescriptor.hasDualAccuracy

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.VehicleDescriptor"
}

### battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.VehicleDescriptor.hasHydraulicChassis

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.VehicleDescriptor"
}

### battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.VehicleDescriptor.hasRocketAcceleration

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.VehicleDescriptor"
}

### battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.VehicleDescriptor.hasSiegeMode

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.VehicleDescriptor"
}

### battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.VehicleDescriptor.hasSpeedometer

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.VehicleDescriptor"
}

### battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.VehicleDescriptor.hasStagedJetBoosters

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.VehicleDescriptor"
}

### battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.VehicleDescriptor.hasTag

- Kind: method
- Signature: (self, tag)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.VehicleDescriptor", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "tag"
    ], 
    "code_flags": 24579, 
    "defaults": [], 
    "filename": "scripts/common/items/vehicles.py", 
    "first_line": 2553, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.VehicleDescriptor.hasTurboshaftEngine

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.VehicleDescriptor"
}

### battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.VehicleDescriptor.hasWheeledDash

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.VehicleDescriptor"
}

### battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.VehicleDescriptor.installComponent

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.VehicleDescriptor", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "compactDescr", 
      "positionIndex"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "0"
    ], 
    "filename": "scripts/common/items/vehicles.py", 
    "first_line": 1513, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.VehicleDescriptor.installCustomRoleSlot

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.VehicleDescriptor", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "customRoleSlotTypeId", 
      "rebuildAttrs"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "True"
    ], 
    "filename": "scripts/common/items/vehicles.py", 
    "first_line": 1174, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.VehicleDescriptor.installEnhancements

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.VehicleDescriptor", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "enhancements", 
      "rebuildAttrs"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "True"
    ], 
    "filename": "scripts/common/items/vehicles.py", 
    "first_line": 1437, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.VehicleDescriptor.installModifications

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.VehicleDescriptor", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "modificationIDs", 
      "rebuildAttrs"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "True"
    ], 
    "filename": "scripts/common/items/vehicles.py", 
    "first_line": 1181, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.VehicleDescriptor.installOptDevsSequence

- Kind: method
- Signature: (self, optDevSequence)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.VehicleDescriptor", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "optDevSequence"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/items/vehicles.py", 
    "first_line": 1619, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.VehicleDescriptor.installOptionalDevice

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.VehicleDescriptor", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "compactDescr", 
      "slotIdx", 
      "rebuildAttrs"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "True"
    ], 
    "filename": "scripts/common/items/vehicles.py", 
    "first_line": 1638, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.VehicleDescriptor.installTurret

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.VehicleDescriptor", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "turretCompactDescr", 
      "gunCompactDescr", 
      "positionIndex"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "0"
    ], 
    "filename": "scripts/common/items/vehicles.py", 
    "first_line": 1409, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.VehicleDescriptor.isAutoShootGunVehicle

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.VehicleDescriptor"
}

### battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.VehicleDescriptor.isDualgunVehicle

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.VehicleDescriptor"
}

### battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.VehicleDescriptor.isHullAimingAvailable

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.VehicleDescriptor"
}

### battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.VehicleDescriptor.isPitchHullAimingAvailable

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.VehicleDescriptor"
}

### battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.VehicleDescriptor.isTrackWithinTrack

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.VehicleDescriptor"
}

### battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.VehicleDescriptor.isTwinGunVehicle

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.VehicleDescriptor"
}

### battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.VehicleDescriptor.isUnlimitedClipVehicle

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.VehicleDescriptor"
}

### battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.VehicleDescriptor.isWheeledOnMoveRotation

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.VehicleDescriptor"
}

### battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.VehicleDescriptor.isWheeledOnSpotRotation

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.VehicleDescriptor"
}

### battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.VehicleDescriptor.isWheeledVehicle

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.VehicleDescriptor"
}

### battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.VehicleDescriptor.isYawHullAimingAvailable

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.VehicleDescriptor"
}

### battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.VehicleDescriptor.iterOptDevsWithSlots

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.VehicleDescriptor", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24675, 
    "defaults": [], 
    "filename": "scripts/common/items/vehicles.py", 
    "first_line": 1717, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.VehicleDescriptor.keepPrereqs

- Kind: method
- Signature: (self, prereqs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.VehicleDescriptor", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "prereqs"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/items/vehicles.py", 
    "first_line": 2122, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.VehicleDescriptor.makeCompactDescr

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.VehicleDescriptor", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/items/vehicles.py", 
    "first_line": 1754, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.VehicleDescriptor.maxHealth

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.VehicleDescriptor"
}

### battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.VehicleDescriptor.maxHullAimingPitch

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.VehicleDescriptor"
}

### battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.VehicleDescriptor.mayInstallComponent

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.VehicleDescriptor", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "compactDescr", 
      "positionIndex", 
      "optDevicesLayouts"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "0", 
      ""
    ], 
    "filename": "scripts/common/items/vehicles.py", 
    "first_line": 1463, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.VehicleDescriptor.mayInstallOptDevsSequence

- Kind: method
- Signature: (self, optDevSequence)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.VehicleDescriptor", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "optDevSequence"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/items/vehicles.py", 
    "first_line": 1589, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.VehicleDescriptor.mayInstallOptionalDevice

- Kind: method
- Signature: (self, compactDescr, slotIdx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.VehicleDescriptor", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "compactDescr", 
      "slotIdx"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/items/vehicles.py", 
    "first_line": 1562, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.VehicleDescriptor.mayInstallTurret

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.VehicleDescriptor", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "turretCompactDescr", 
      "gunCompactDescr", 
      "positionIndex", 
      "optDevicesLayouts"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "0", 
      ""
    ], 
    "filename": "scripts/common/items/vehicles.py", 
    "first_line": 1362, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.VehicleDescriptor.maySwapOptionalDevice

- Kind: method
- Signature: (self, leftID, rightID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.VehicleDescriptor", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "leftID", 
      "rightID"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/items/vehicles.py", 
    "first_line": 1689, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.VehicleDescriptor.minHullAimingPitch

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.VehicleDescriptor"
}

### battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.VehicleDescriptor.modifications

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.VehicleDescriptor"
}

### battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.VehicleDescriptor.objectSlots

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.VehicleDescriptor"
}

### battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.VehicleDescriptor.onSiegeStateChanged

- Kind: method
- Signature: (self, siegeMode)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.VehicleDescriptor", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "siegeMode"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/items/vehicles.py", 
    "first_line": 1116, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.VehicleDescriptor.prerequisites

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.VehicleDescriptor", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "newPhysic", 
      "styleName"
    ], 
    "code_flags": 24579, 
    "defaults": [
      "True", 
      ""
    ], 
    "filename": "scripts/common/items/vehicles.py", 
    "first_line": 2007, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.VehicleDescriptor.rebuildAttrs

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.VehicleDescriptor", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/items/vehicles.py", 
    "first_line": 1502, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.VehicleDescriptor.removeOptionalDevice

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.VehicleDescriptor", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "slotIdx", 
      "rebuildAttrs"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "True"
    ], 
    "filename": "scripts/common/items/vehicles.py", 
    "first_line": 1665, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.VehicleDescriptor.role

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.VehicleDescriptor"
}

### battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.VehicleDescriptor.rollingFriction

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.VehicleDescriptor"
}

### battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.VehicleDescriptor.setCamouflage

- Kind: method
- Signature: (self, position, camouflageID, startTime, durationDays)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.VehicleDescriptor", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "position", 
      "camouflageID", 
      "startTime", 
      "durationDays"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/items/vehicles.py", 
    "first_line": 1197, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.VehicleDescriptor.setPlayerEmblem

- Kind: method
- Signature: (self, position, emblemID, startTime, durationDays)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.VehicleDescriptor", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "position", 
      "emblemID", 
      "startTime", 
      "durationDays"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/items/vehicles.py", 
    "first_line": 1239, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.VehicleDescriptor.setPlayerInscription

- Kind: method
- Signature: (self, position, inscriptionID, startTime, durationDays, color)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.VehicleDescriptor", 
  "signature_details": {
    "arg_count": 6, 
    "argument_names": [
      "self", 
      "position", 
      "inscriptionID", 
      "startTime", 
      "durationDays", 
      "color"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/items/vehicles.py", 
    "first_line": 1286, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.VehicleDescriptor.shootExtraName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.VehicleDescriptor"
}

### battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.VehicleDescriptor.swapOptionalDevice

- Kind: method
- Signature: (self, leftID, rightID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.VehicleDescriptor", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "leftID", 
      "rightID"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/items/vehicles.py", 
    "first_line": 1703, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.getWholeVehModels

- Kind: function
- Signature: (vDesc)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "vDesc"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/appearance_cache_ctrls/__init__.py", 
    "first_line": 10, 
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

- battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.BattleRoyaleAppearanceCacheController — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.BattleRoyaleAppearanceCacheController._precacheExtraResources (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.BattleRoyaleAppearanceCacheController — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.BattleRoyaleAppearanceCacheController.arenaLoadCompleted (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.BattleRoyaleAppearanceCacheController — INHERITS → gui.battle_control.controllers.appearance_cache_ctrls.default_appearance_cache_ctrl.DefaultAppearanceCacheController (Runtime class __bases__)
- battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.DefaultAppearanceCacheController — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.DefaultAppearanceCacheController._DefaultAppearanceCacheController__cacheVehicle (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.DefaultAppearanceCacheController — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.DefaultAppearanceCacheController._addListeners (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.DefaultAppearanceCacheController — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.DefaultAppearanceCacheController._cacheAllVehicles (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.DefaultAppearanceCacheController — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.DefaultAppearanceCacheController._cachePlayerGroupVehicles (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.DefaultAppearanceCacheController — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.DefaultAppearanceCacheController._onPlayerGroupsUpdated (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.DefaultAppearanceCacheController — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.DefaultAppearanceCacheController._precache (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.DefaultAppearanceCacheController — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.DefaultAppearanceCacheController._removeListeners (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.DefaultAppearanceCacheController — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.DefaultAppearanceCacheController._setCacheAppearanceFunc (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.DefaultAppearanceCacheController — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.DefaultAppearanceCacheController.addVehicleInfo (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.DefaultAppearanceCacheController — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.DefaultAppearanceCacheController.arenaLoadCompleted (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.DefaultAppearanceCacheController — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.DefaultAppearanceCacheController.getAppearance (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.DefaultAppearanceCacheController — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.DefaultAppearanceCacheController.getControllerID (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.DefaultAppearanceCacheController — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.DefaultAppearanceCacheController.invalidateVehiclesInfo (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.DefaultAppearanceCacheController — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.DefaultAppearanceCacheController.reloadAppearance (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.DefaultAppearanceCacheController — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.DefaultAppearanceCacheController.startControl (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.DefaultAppearanceCacheController — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.DefaultAppearanceCacheController.stopControl (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.DefaultAppearanceCacheController — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.DefaultAppearanceCacheController.updateVehiclesInfo (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.DefaultAppearanceCacheController — INHERITS → gui.battle_control.arena_info.interfaces.IAppearanceCacheController (Runtime class __bases__)
- battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.VehicleDescriptor — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.VehicleDescriptor._VehicleDescriptor__applyExternalData (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.VehicleDescriptor — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.VehicleDescriptor._VehicleDescriptor__checkCompatibilityWithOptDevices (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.VehicleDescriptor — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.VehicleDescriptor._VehicleDescriptor__computeWeight (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.VehicleDescriptor — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.VehicleDescriptor._VehicleDescriptor__getChassisEffectNames (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.VehicleDescriptor — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.VehicleDescriptor._VehicleDescriptor__getExtDataValue (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.VehicleDescriptor — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.VehicleDescriptor._VehicleDescriptor__getIsHullAimingAvailable (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.VehicleDescriptor — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.VehicleDescriptor._VehicleDescriptor__get_boundingRadius (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.VehicleDescriptor — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.VehicleDescriptor._VehicleDescriptor__initFromCompactDescr (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.VehicleDescriptor — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.VehicleDescriptor._VehicleDescriptor__installGun (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.VehicleDescriptor — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.VehicleDescriptor._VehicleDescriptor__recoveryOriginalComponents (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.VehicleDescriptor — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.VehicleDescriptor._VehicleDescriptor__selectBestHull (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.VehicleDescriptor — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.VehicleDescriptor._VehicleDescriptor__selectTurretForGun (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.VehicleDescriptor — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.VehicleDescriptor._VehicleDescriptor__setHullAndCall (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.VehicleDescriptor — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.VehicleDescriptor._VehicleDescriptor__set_activeGunShotIndex (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.VehicleDescriptor — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.VehicleDescriptor._VehicleDescriptor__set_activeGunShotPosition (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.VehicleDescriptor — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.VehicleDescriptor._VehicleDescriptor__set_activeTurretPos (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.VehicleDescriptor — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.VehicleDescriptor._VehicleDescriptor__updateAttributes (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.VehicleDescriptor — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.VehicleDescriptor._rebuildOptDevSlotsMap (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.VehicleDescriptor — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.VehicleDescriptor._updateSupplySlots (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.VehicleDescriptor — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.VehicleDescriptor.applyDescrModifyAttrs (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.VehicleDescriptor — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.VehicleDescriptor.applyModificationsAttrs (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.VehicleDescriptor — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.VehicleDescriptor.applyOptDevFactorsForAspect (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.VehicleDescriptor — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.VehicleDescriptor.applyOptionalDevicesMiscAttrs (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.VehicleDescriptor — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.VehicleDescriptor.computeBaseInvisibility (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.VehicleDescriptor — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.VehicleDescriptor.getComponentsByType (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.VehicleDescriptor — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.VehicleDescriptor.getCost (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.VehicleDescriptor — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.VehicleDescriptor.getDevices (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.VehicleDescriptor — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.VehicleDescriptor.getHitTesterManagers (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.VehicleDescriptor — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.VehicleDescriptor.getMaxRepairCost (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.VehicleDescriptor — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.VehicleDescriptor.getModificationsFilter (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.VehicleDescriptor — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.VehicleDescriptor.getOptDevSupplySlot (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.VehicleDescriptor — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.VehicleDescriptor.getPostProgressionDynAttrs (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.VehicleDescriptor — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.VehicleDescriptor.getPostProgressionModifications (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.VehicleDescriptor — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.VehicleDescriptor.getShot (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.VehicleDescriptor — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.VehicleDescriptor.getSlotPrefabs (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.VehicleDescriptor — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.VehicleDescriptor.hasTag (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.VehicleDescriptor — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.VehicleDescriptor.installComponent (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.VehicleDescriptor — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.VehicleDescriptor.installCustomRoleSlot (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.VehicleDescriptor — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.VehicleDescriptor.installEnhancements (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.VehicleDescriptor — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.VehicleDescriptor.installModifications (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.VehicleDescriptor — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.VehicleDescriptor.installOptDevsSequence (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.VehicleDescriptor — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.VehicleDescriptor.installOptionalDevice (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.VehicleDescriptor — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.VehicleDescriptor.installTurret (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.VehicleDescriptor — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.VehicleDescriptor.iterOptDevsWithSlots (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.VehicleDescriptor — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.VehicleDescriptor.keepPrereqs (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.VehicleDescriptor — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.VehicleDescriptor.makeCompactDescr (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.VehicleDescriptor — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.VehicleDescriptor.mayInstallComponent (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.VehicleDescriptor — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.VehicleDescriptor.mayInstallOptDevsSequence (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.VehicleDescriptor — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.VehicleDescriptor.mayInstallOptionalDevice (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.VehicleDescriptor — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.VehicleDescriptor.mayInstallTurret (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.VehicleDescriptor — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.VehicleDescriptor.maySwapOptionalDevice (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.VehicleDescriptor — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.VehicleDescriptor.onSiegeStateChanged (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.VehicleDescriptor — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.VehicleDescriptor.prerequisites (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.VehicleDescriptor — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.VehicleDescriptor.rebuildAttrs (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.VehicleDescriptor — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.VehicleDescriptor.removeOptionalDevice (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.VehicleDescriptor — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.VehicleDescriptor.setCamouflage (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.VehicleDescriptor — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.VehicleDescriptor.setPlayerEmblem (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.VehicleDescriptor — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.VehicleDescriptor.setPlayerInscription (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.VehicleDescriptor — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.VehicleDescriptor.swapOptionalDevice (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.VehicleDescriptor — DECLARES_PROPERTY → battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.VehicleDescriptor.activeGunShotIndex (Runtime property descriptor)
- battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.VehicleDescriptor — DECLARES_PROPERTY → battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.VehicleDescriptor.activeGunShotPosition (Runtime property descriptor)
- battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.VehicleDescriptor — DECLARES_PROPERTY → battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.VehicleDescriptor.activeTurretPosition (Runtime property descriptor)
- battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.VehicleDescriptor — DECLARES_PROPERTY → battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.VehicleDescriptor.boundingRadius (Runtime property descriptor)
- battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.VehicleDescriptor — DECLARES_PROPERTY → battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.VehicleDescriptor.chassisCfg (Runtime property descriptor)
- battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.VehicleDescriptor — DECLARES_PROPERTY → battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.VehicleDescriptor.clipReloadExtraName (Runtime property descriptor)
- battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.VehicleDescriptor — DECLARES_PROPERTY → battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.VehicleDescriptor.customRoleSlotTypeId (Runtime property descriptor)
- battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.VehicleDescriptor — DECLARES_PROPERTY → battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.VehicleDescriptor.defaultMaxHealth (Runtime property descriptor)
- battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.VehicleDescriptor — DECLARES_PROPERTY → battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.VehicleDescriptor.gunReloadExtraName (Runtime property descriptor)
- battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.VehicleDescriptor — DECLARES_PROPERTY → battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.VehicleDescriptor.hasAutoSiegeMode (Runtime property descriptor)
- battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.VehicleDescriptor — DECLARES_PROPERTY → battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.VehicleDescriptor.hasBurnout (Runtime property descriptor)
- battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.VehicleDescriptor — DECLARES_PROPERTY → battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.VehicleDescriptor.hasBurst (Runtime property descriptor)
- battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.VehicleDescriptor — DECLARES_PROPERTY → battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.VehicleDescriptor.hasCharge (Runtime property descriptor)
- battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.VehicleDescriptor — DECLARES_PROPERTY → battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.VehicleDescriptor.hasDualAccuracy (Runtime property descriptor)
- battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.VehicleDescriptor — DECLARES_PROPERTY → battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.VehicleDescriptor.hasHydraulicChassis (Runtime property descriptor)
- battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.VehicleDescriptor — DECLARES_PROPERTY → battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.VehicleDescriptor.hasRocketAcceleration (Runtime property descriptor)
- battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.VehicleDescriptor — DECLARES_PROPERTY → battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.VehicleDescriptor.hasSiegeMode (Runtime property descriptor)
- battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.VehicleDescriptor — DECLARES_PROPERTY → battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.VehicleDescriptor.hasSpeedometer (Runtime property descriptor)
- battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.VehicleDescriptor — DECLARES_PROPERTY → battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.VehicleDescriptor.hasStagedJetBoosters (Runtime property descriptor)
- battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.VehicleDescriptor — DECLARES_PROPERTY → battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.VehicleDescriptor.hasTurboshaftEngine (Runtime property descriptor)
- battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.VehicleDescriptor — DECLARES_PROPERTY → battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.VehicleDescriptor.hasWheeledDash (Runtime property descriptor)
- battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.VehicleDescriptor — DECLARES_PROPERTY → battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.VehicleDescriptor.isAutoShootGunVehicle (Runtime property descriptor)
- battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.VehicleDescriptor — DECLARES_PROPERTY → battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.VehicleDescriptor.isDualgunVehicle (Runtime property descriptor)
- battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.VehicleDescriptor — DECLARES_PROPERTY → battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.VehicleDescriptor.isHullAimingAvailable (Runtime property descriptor)
- battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.VehicleDescriptor — DECLARES_PROPERTY → battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.VehicleDescriptor.isPitchHullAimingAvailable (Runtime property descriptor)
- battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.VehicleDescriptor — DECLARES_PROPERTY → battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.VehicleDescriptor.isTrackWithinTrack (Runtime property descriptor)
- battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.VehicleDescriptor — DECLARES_PROPERTY → battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.VehicleDescriptor.isTwinGunVehicle (Runtime property descriptor)
- battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.VehicleDescriptor — DECLARES_PROPERTY → battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.VehicleDescriptor.isUnlimitedClipVehicle (Runtime property descriptor)
- battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.VehicleDescriptor — DECLARES_PROPERTY → battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.VehicleDescriptor.isWheeledOnMoveRotation (Runtime property descriptor)
- battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.VehicleDescriptor — DECLARES_PROPERTY → battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.VehicleDescriptor.isWheeledOnSpotRotation (Runtime property descriptor)
- battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.VehicleDescriptor — DECLARES_PROPERTY → battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.VehicleDescriptor.isWheeledVehicle (Runtime property descriptor)
- battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.VehicleDescriptor — DECLARES_PROPERTY → battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.VehicleDescriptor.isYawHullAimingAvailable (Runtime property descriptor)
- battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.VehicleDescriptor — DECLARES_PROPERTY → battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.VehicleDescriptor.maxHealth (Runtime property descriptor)
- battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.VehicleDescriptor — DECLARES_PROPERTY → battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.VehicleDescriptor.maxHullAimingPitch (Runtime property descriptor)
- battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.VehicleDescriptor — DECLARES_PROPERTY → battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.VehicleDescriptor.minHullAimingPitch (Runtime property descriptor)
- battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.VehicleDescriptor — DECLARES_PROPERTY → battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.VehicleDescriptor.modifications (Runtime property descriptor)
- battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.VehicleDescriptor — DECLARES_PROPERTY → battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.VehicleDescriptor.objectSlots (Runtime property descriptor)
- battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.VehicleDescriptor — DECLARES_PROPERTY → battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.VehicleDescriptor.role (Runtime property descriptor)
- battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.VehicleDescriptor — DECLARES_PROPERTY → battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.VehicleDescriptor.rollingFriction (Runtime property descriptor)
- battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.VehicleDescriptor — DECLARES_PROPERTY → battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.VehicleDescriptor.shootExtraName (Runtime property descriptor)
- battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.VehicleDescriptor — INHERITS → __builtin__.object (Runtime class __bases__)
- battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl — IMPORTS → BigWorld (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T11:48:58Z | runtime_introspection | Read-only REPL inventory: 123 symbols and 122 relationships.
