# gui.battle_control.controllers.consumables.ammo_ctrl runtime API

- Module: gui.battle_control.controllers.consumables.ammo_ctrl
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:06:09Z
- Symbols: 334
- Resources: 0

## Runtime symbols

### gui.battle_control.controllers.consumables.ammo_ctrl

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 74, 
  "attribute_names": [
    "ARENA_PERIOD", 
    "AUTOLOADERBOOSTVIEWSTATES", 
    "AmmoController", 
    "AmmoReplayPlayer", 
    "AmmoReplayRecorder", 
    "AmmoShootPossibility", 
    "AmmoStatesROCollection", 
    "AmmoStatesRWCollection", 
    "AutoReloadingBoostStates", 
    "BATTLE_CTRL_ID", 
    "BONUS_CAPS", 
    "BigWorld", 
    "CANT_SHOOT_ERROR", 
    "CANT_SHOOT_PRIORITIES", 
    "CONST_CONTAINER", 
    "CommandMapping", 
    "Event", 
    "ExtraShotClipStates", 
    "IAmmoListener", 
    "IBattleSessionProvider", 
    "IGunReloadingSnapshot", 
    "IGunReloadingState", 
    "KPI", 
    "LOG_CODEPOINT_WARNING", 
    "LOG_ERROR", 
    "MethodsRules", 
    "ReloadEffectStrategy", 
    "ReloadRestriction", 
    "ReloadingTimeSnapshot", 
    "ReloadingTimeState", 
    "ReprInjector", 
    "SHELL_QUANTITY_UNKNOWN", 
    "SHELL_SET_RESULT", 
    "STATIONARY_RELOAD_STATE", 
    "StationaryReloadAmmoState", 
    "VEHICLE_SETTING", 
    "VehicleBuilder", 
    "VehicleMechanicKeys", 
    "ViewComponentsController", 
    "_AutoReloadingBoostStateCtrl", 
    "_AutoShootsCtrl", 
    "_BurstSettings", 
    "_ClipSettings", 
    "_DEFAULT_GUN_SETTINGS", 
    "_DUPLET_SHELLS_AMOUNT", 
    "_DualGunShellChangeTime", 
    "_GunSettings", 
    "_HUNDRED_PERCENT", 
    "_IGNORED_RELOADING_TIME", 
    "_TIME_CORRECTION_THRESHOLD", 
    "_logger", 
    "absolute_import", 
    "aggregateKpi", 
    "avatar_getter", 
    "cached_property", 
    "ceil", 
    "defaultdict", 
    "dependency", 
    "division", 
    "fabs", 
    "first", 
    "getExtraReloadTime", 
    "getMechanicFromMechanicsParams", 
    "isMechanicInMechanicsParams", 
    "kpiFromCrewSkills", 
    "logging", 
    "math_utils", 
    "namedtuple", 
    "round_py2_style_int", 
    "typing", 
    "vehicles", 
    "viewitems", 
    "viewvalues", 
    "weakref"
  ]
}

### gui.battle_control.controllers.consumables.ammo_ctrl.ARENA_PERIOD

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "AFTERBATTLE", 
    "BATTLE", 
    "IDLE", 
    "PREBATTLE", 
    "WAITING"
  ], 
  "bases": []
}

### gui.battle_control.controllers.consumables.ammo_ctrl.AUTOLOADERBOOSTVIEWSTATES

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "CHARGED", 
    "INVISIBLE", 
    "RECHARGE", 
    "WAITING_TO_START"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.battle_control.controllers.consumables.ammo_ctrl.AmmoController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 76, 
  "attribute_names": [
    "_AmmoController__canChangeShell", 
    "_AmmoController__collectAmmoStates", 
    "_AmmoController__computePredictedReloadingTime", 
    "_AmmoController__getFirstAvailableShell", 
    "_AmmoController__getPredictedLoadShells", 
    "_AmmoController__getPredictedNextShells", 
    "_AmmoController__getPredictedPartiallyReloadingTime", 
    "_AmmoController__guiSessionProvider", 
    "_AmmoController__isBattlePeriod", 
    "_AmmoController__isClipResetAvailable", 
    "_AmmoController__isInfiniteShell", 
    "_AmmoController__notifyAboutAutoReloadTimeChanges", 
    "_AmmoController__onCurrentShellChanged", 
    "_AmmoController__onNextShellChanged", 
    "_AmmoController__shotFail", 
    "_AmmoController__updateAmmoStates", 
    "_AmmoController__updatePartiallyReloadingState", 
    "_AmmoController__updateStationaryReloadingState", 
    "ammoStatesInfo", 
    "canQuickShellChange", 
    "canShoot", 
    "changeSetting", 
    "clear", 
    "clearAmmo", 
    "getAllShellsQuantityLeft", 
    "getClipPercentLeft", 
    "getControllerID", 
    "getCurrentShellCD", 
    "getCurrentShells", 
    "getDualGunShellChangeTime", 
    "getGunReloadingState", 
    "getGunSettings", 
    "getIntuitionReloadInProcess", 
    "getNextSettingCode", 
    "getNextShellCD", 
    "getOrderedShellsLayout", 
    "getPartiallyReloadingClipState", 
    "getPredictedState", 
    "getQuickShellChangeTimes", 
    "getRelloadEffect", 
    "getShellChangeTime", 
    "getShells", 
    "getShellsLayout", 
    "getShellsOrderIter", 
    "getShellsQuantityLeft", 
    "getSpecialReloadMessage", 
    "getStationaryReloadState", 
    "handleAmmoChoice", 
    "hasPreselectedShell", 
    "isGunReloading", 
    "isShootPossible", 
    "postBattle", 
    "preprocessGunReloadTime", 
    "preprocessStationaryGunReloadTime", 
    "refreshGunReloading", 
    "reloadClip", 
    "resetShellsSettings", 
    "setClipReloadTime", 
    "setCurrentShellCD", 
    "setDualGunQuickChangeReady", 
    "setDualGunShellChangeTime", 
    "setGunReloadTime", 
    "setGunSettings", 
    "setNextShellCD", 
    "setQuickChangerFactor", 
    "setServerGunReloadTime", 
    "setShells", 
    "setViewComponents", 
    "shellInAmmo", 
    "startControl", 
    "stopControl", 
    "triggerReloadEffect", 
    "updateAmmoStates", 
    "updateForNewSetup", 
    "updateShellChangeTime", 
    "updateVehicleQuickShellChanger"
  ], 
  "bases": [
    "gui.shared.utils.MethodsRules.MethodsRules", 
    "gui.battle_control.view_components.ViewComponentsController"
  ]
}

### gui.battle_control.controllers.consumables.ammo_ctrl.AmmoController._AmmoController__canChangeShell

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.consumables.ammo_ctrl.AmmoController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/consumables/ammo_ctrl.py", 
    "first_line": 1705, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.consumables.ammo_ctrl.AmmoController._AmmoController__collectAmmoStates

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.consumables.ammo_ctrl.AmmoController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/consumables/ammo_ctrl.py", 
    "first_line": 1750, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.consumables.ammo_ctrl.AmmoController._AmmoController__computePredictedReloadingTime

- Kind: method
- Signature: (self, shellCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.consumables.ammo_ctrl.AmmoController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "shellCD"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/consumables/ammo_ctrl.py", 
    "first_line": 1745, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.consumables.ammo_ctrl.AmmoController._AmmoController__getFirstAvailableShell

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.consumables.ammo_ctrl.AmmoController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "notAvailableCD"
    ], 
    "code_flags": 24579, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/battle_control/controllers/consumables/ammo_ctrl.py", 
    "first_line": 1718, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.consumables.ammo_ctrl.AmmoController._AmmoController__getPredictedLoadShells

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.consumables.ammo_ctrl.AmmoController", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "isBattlePeriod", 
      "isLastCurrShells", 
      "shotsAmount", 
      "force"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/gui/battle_control/controllers/consumables/ammo_ctrl.py", 
    "first_line": 1721, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.consumables.ammo_ctrl.AmmoController._AmmoController__getPredictedNextShells

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.consumables.ammo_ctrl.AmmoController", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "isLastCurrShells", 
      "shotsAmount", 
      "force"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/gui/battle_control/controllers/consumables/ammo_ctrl.py", 
    "first_line": 1726, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.consumables.ammo_ctrl.AmmoController._AmmoController__getPredictedPartiallyReloadingTime

- Kind: method
- Signature: (self, shotsAmount)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.consumables.ammo_ctrl.AmmoController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "shotsAmount"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/consumables/ammo_ctrl.py", 
    "first_line": 1737, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.consumables.ammo_ctrl.AmmoController._AmmoController__isBattlePeriod

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.consumables.ammo_ctrl.AmmoController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/consumables/ammo_ctrl.py", 
    "first_line": 1679, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.consumables.ammo_ctrl.AmmoController._AmmoController__isClipResetAvailable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.consumables.ammo_ctrl.AmmoController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/consumables/ammo_ctrl.py", 
    "first_line": 1682, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.consumables.ammo_ctrl.AmmoController._AmmoController__isInfiniteShell

- Kind: method
- Signature: (self, intCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.consumables.ammo_ctrl.AmmoController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "intCD"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/consumables/ammo_ctrl.py", 
    "first_line": 1685, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.consumables.ammo_ctrl.AmmoController._AmmoController__notifyAboutAutoReloadTimeChanges

- Kind: method
- Signature: (self, isSlowed)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.consumables.ammo_ctrl.AmmoController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "isSlowed"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/consumables/ammo_ctrl.py", 
    "first_line": 1714, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.consumables.ammo_ctrl.AmmoController._AmmoController__onCurrentShellChanged

- Kind: method
- Signature: (self, intCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.consumables.ammo_ctrl.AmmoController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "intCD"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/consumables/ammo_ctrl.py", 
    "first_line": 1695, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.consumables.ammo_ctrl.AmmoController._AmmoController__onNextShellChanged

- Kind: method
- Signature: (self, intCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.consumables.ammo_ctrl.AmmoController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "intCD"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/consumables/ammo_ctrl.py", 
    "first_line": 1700, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.consumables.ammo_ctrl.AmmoController._AmmoController__shotFail

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.consumables.ammo_ctrl.AmmoController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/consumables/ammo_ctrl.py", 
    "first_line": 1708, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.consumables.ammo_ctrl.AmmoController._AmmoController__updateAmmoStates

- Kind: method
- Signature: (self, ammoStates)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.consumables.ammo_ctrl.AmmoController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "ammoStates"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/consumables/ammo_ctrl.py", 
    "first_line": 1754, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.consumables.ammo_ctrl.AmmoController._AmmoController__updatePartiallyReloadingState

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.consumables.ammo_ctrl.AmmoController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "force"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/gui/battle_control/controllers/consumables/ammo_ctrl.py", 
    "first_line": 1763, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.consumables.ammo_ctrl.AmmoController._AmmoController__updateStationaryReloadingState

- Kind: method
- Signature: (self, prevAmmoStatesInfo, newAmmoStatesInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.consumables.ammo_ctrl.AmmoController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "prevAmmoStatesInfo", 
      "newAmmoStatesInfo"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/consumables/ammo_ctrl.py", 
    "first_line": 1781, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.consumables.ammo_ctrl.AmmoController.ammoStatesInfo

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.consumables.ammo_ctrl.AmmoController"
}

### gui.battle_control.controllers.consumables.ammo_ctrl.AmmoController.canQuickShellChange

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.consumables.ammo_ctrl.AmmoController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/consumables/ammo_ctrl.py", 
    "first_line": 1603, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.consumables.ammo_ctrl.AmmoController.canShoot

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.consumables.ammo_ctrl.AmmoController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "isRepeat"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/gui/battle_control/controllers/consumables/ammo_ctrl.py", 
    "first_line": 1497, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.consumables.ammo_ctrl.AmmoController.changeSetting

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.consumables.ammo_ctrl.AmmoController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "intCD", 
      "avatar"
    ], 
    "code_flags": 24643, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/battle_control/controllers/consumables/ammo_ctrl.py", 
    "first_line": 1450, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.consumables.ammo_ctrl.AmmoController.clear

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.consumables.ammo_ctrl.AmmoController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "leave"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "True"
    ], 
    "filename": "scripts/client/gui/battle_control/controllers/consumables/ammo_ctrl.py", 
    "first_line": 832, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.consumables.ammo_ctrl.AmmoController.clearAmmo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.consumables.ammo_ctrl.AmmoController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/consumables/ammo_ctrl.py", 
    "first_line": 1532, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.consumables.ammo_ctrl.AmmoController.getAllShellsQuantityLeft

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.consumables.ammo_ctrl.AmmoController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/consumables/ammo_ctrl.py", 
    "first_line": 1353, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.consumables.ammo_ctrl.AmmoController.getClipPercentLeft

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.consumables.ammo_ctrl.AmmoController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/consumables/ammo_ctrl.py", 
    "first_line": 1359, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.consumables.ammo_ctrl.AmmoController.getControllerID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.consumables.ammo_ctrl.AmmoController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/consumables/ammo_ctrl.py", 
    "first_line": 823, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.consumables.ammo_ctrl.AmmoController.getCurrentShellCD

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.consumables.ammo_ctrl.AmmoController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/consumables/ammo_ctrl.py", 
    "first_line": 965, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.consumables.ammo_ctrl.AmmoController.getCurrentShells

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.consumables.ammo_ctrl.AmmoController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/consumables/ammo_ctrl.py", 
    "first_line": 1321, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.consumables.ammo_ctrl.AmmoController.getDualGunShellChangeTime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.consumables.ammo_ctrl.AmmoController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/consumables/ammo_ctrl.py", 
    "first_line": 1547, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.consumables.ammo_ctrl.AmmoController.getGunReloadingState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.consumables.ammo_ctrl.AmmoController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/consumables/ammo_ctrl.py", 
    "first_line": 1242, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.consumables.ammo_ctrl.AmmoController.getGunSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.consumables.ammo_ctrl.AmmoController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/consumables/ammo_ctrl.py", 
    "first_line": 869, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.consumables.ammo_ctrl.AmmoController.getIntuitionReloadInProcess

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.consumables.ammo_ctrl.AmmoController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/consumables/ammo_ctrl.py", 
    "first_line": 1619, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.consumables.ammo_ctrl.AmmoController.getNextSettingCode

- Kind: method
- Signature: (self, intCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.consumables.ammo_ctrl.AmmoController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "intCD"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/consumables/ammo_ctrl.py", 
    "first_line": 1420, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.consumables.ammo_ctrl.AmmoController.getNextShellCD

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.consumables.ammo_ctrl.AmmoController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/consumables/ammo_ctrl.py", 
    "first_line": 936, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.consumables.ammo_ctrl.AmmoController.getOrderedShellsLayout

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.consumables.ammo_ctrl.AmmoController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/consumables/ammo_ctrl.py", 
    "first_line": 1298, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.consumables.ammo_ctrl.AmmoController.getPartiallyReloadingClipState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.consumables.ammo_ctrl.AmmoController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/consumables/ammo_ctrl.py", 
    "first_line": 1248, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.consumables.ammo_ctrl.AmmoController.getPredictedState

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.consumables.ammo_ctrl.AmmoController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "shotsAmount"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "-1"
    ], 
    "filename": "scripts/client/gui/battle_control/controllers/consumables/ammo_ctrl.py", 
    "first_line": 1651, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.consumables.ammo_ctrl.AmmoController.getQuickShellChangeTimes

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.consumables.ammo_ctrl.AmmoController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/consumables/ammo_ctrl.py", 
    "first_line": 1567, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.consumables.ammo_ctrl.AmmoController.getRelloadEffect

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.consumables.ammo_ctrl.AmmoController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/consumables/ammo_ctrl.py", 
    "first_line": 1236, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.consumables.ammo_ctrl.AmmoController.getShellChangeTime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.consumables.ammo_ctrl.AmmoController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/consumables/ammo_ctrl.py", 
    "first_line": 1269, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.consumables.ammo_ctrl.AmmoController.getShells

- Kind: method
- Signature: (self, intCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.consumables.ammo_ctrl.AmmoController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "intCD"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/consumables/ammo_ctrl.py", 
    "first_line": 1278, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.consumables.ammo_ctrl.AmmoController.getShellsLayout

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.consumables.ammo_ctrl.AmmoController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/consumables/ammo_ctrl.py", 
    "first_line": 1315, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.consumables.ammo_ctrl.AmmoController.getShellsOrderIter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.consumables.ammo_ctrl.AmmoController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/consumables/ammo_ctrl.py", 
    "first_line": 1312, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.consumables.ammo_ctrl.AmmoController.getShellsQuantityLeft

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.consumables.ammo_ctrl.AmmoController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "isReloadingFinished"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/gui/battle_control/controllers/consumables/ammo_ctrl.py", 
    "first_line": 1330, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.consumables.ammo_ctrl.AmmoController.getSpecialReloadMessage

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.consumables.ammo_ctrl.AmmoController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/consumables/ammo_ctrl.py", 
    "first_line": 1627, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.consumables.ammo_ctrl.AmmoController.getStationaryReloadState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.consumables.ammo_ctrl.AmmoController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/consumables/ammo_ctrl.py", 
    "first_line": 1622, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.consumables.ammo_ctrl.AmmoController.handleAmmoChoice

- Kind: method
- Signature: (self, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.consumables.ammo_ctrl.AmmoController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "key"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/consumables/ammo_ctrl.py", 
    "first_line": 1631, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.consumables.ammo_ctrl.AmmoController.hasPreselectedShell

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.consumables.ammo_ctrl.AmmoController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/consumables/ammo_ctrl.py", 
    "first_line": 1266, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.consumables.ammo_ctrl.AmmoController.isGunReloading

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.consumables.ammo_ctrl.AmmoController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/consumables/ammo_ctrl.py", 
    "first_line": 1255, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.consumables.ammo_ctrl.AmmoController.isShootPossible

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.consumables.ammo_ctrl.AmmoController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/consumables/ammo_ctrl.py", 
    "first_line": 1261, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.consumables.ammo_ctrl.AmmoController.postBattle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.consumables.ammo_ctrl.AmmoController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/consumables/ammo_ctrl.py", 
    "first_line": 1660, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.consumables.ammo_ctrl.AmmoController.preprocessGunReloadTime

- Kind: method
- Signature: (self, timeLeft, baseTime, ammoStates)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.consumables.ammo_ctrl.AmmoController", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "timeLeft", 
      "baseTime", 
      "ammoStates"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/consumables/ammo_ctrl.py", 
    "first_line": 1106, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.consumables.ammo_ctrl.AmmoController.preprocessStationaryGunReloadTime

- Kind: method
- Signature: (self, timeLeft, baseTime, ammoStates, ammoState)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.consumables.ammo_ctrl.AmmoController", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "timeLeft", 
      "baseTime", 
      "ammoStates", 
      "ammoState"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/consumables/ammo_ctrl.py", 
    "first_line": 1151, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.consumables.ammo_ctrl.AmmoController.refreshGunReloading

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.consumables.ammo_ctrl.AmmoController", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/MethodsRules.py", 
    "first_line": 27, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.battle_control.controllers.consumables.ammo_ctrl.AmmoController.reloadClip

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.consumables.ammo_ctrl.AmmoController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "avatar", 
      "fullResetRequired"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "", 
      "False"
    ], 
    "filename": "scripts/client/gui/battle_control/controllers/consumables/ammo_ctrl.py", 
    "first_line": 1473, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.consumables.ammo_ctrl.AmmoController.resetShellsSettings

- Kind: method
- Signature: (self, currentShellCD, nextShellCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.consumables.ammo_ctrl.AmmoController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "currentShellCD", 
      "nextShellCD"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/consumables/ammo_ctrl.py", 
    "first_line": 893, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.consumables.ammo_ctrl.AmmoController.setClipReloadTime

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.consumables.ammo_ctrl.AmmoController", 
  "signature_details": {
    "arg_count": 7, 
    "argument_names": [
      "self", 
      "timeLeft", 
      "baseTime", 
      "firstClipBaseTime", 
      "isSlowed", 
      "isBoostApplicable", 
      "clipTime"
    ], 
    "code_flags": 24643, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/battle_control/controllers/consumables/ammo_ctrl.py", 
    "first_line": 1201, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.consumables.ammo_ctrl.AmmoController.setCurrentShellCD

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.consumables.ammo_ctrl.AmmoController", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/MethodsRules.py", 
    "first_line": 27, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.battle_control.controllers.consumables.ammo_ctrl.AmmoController.setDualGunQuickChangeReady

- Kind: method
- Signature: (self, ready)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.consumables.ammo_ctrl.AmmoController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "ready"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/consumables/ammo_ctrl.py", 
    "first_line": 1550, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.consumables.ammo_ctrl.AmmoController.setDualGunShellChangeTime

- Kind: method
- Signature: (self, left, right, activeIdx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.consumables.ammo_ctrl.AmmoController", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "left", 
      "right", 
      "activeIdx"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/consumables/ammo_ctrl.py", 
    "first_line": 1539, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.consumables.ammo_ctrl.AmmoController.setGunReloadTime

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.consumables.ammo_ctrl.AmmoController", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/MethodsRules.py", 
    "first_line": 27, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.battle_control.controllers.consumables.ammo_ctrl.AmmoController.setGunSettings

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.consumables.ammo_ctrl.AmmoController", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/MethodsRules.py", 
    "first_line": 27, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.battle_control.controllers.consumables.ammo_ctrl.AmmoController.setNextShellCD

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.consumables.ammo_ctrl.AmmoController", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/MethodsRules.py", 
    "first_line": 27, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.battle_control.controllers.consumables.ammo_ctrl.AmmoController.setQuickChangerFactor

- Kind: method
- Signature: (self, isActive, factor)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.consumables.ammo_ctrl.AmmoController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "isActive", 
      "factor"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/consumables/ammo_ctrl.py", 
    "first_line": 1557, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.consumables.ammo_ctrl.AmmoController.setServerGunReloadTime

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.consumables.ammo_ctrl.AmmoController", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/MethodsRules.py", 
    "first_line": 27, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.battle_control.controllers.consumables.ammo_ctrl.AmmoController.setShells

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.consumables.ammo_ctrl.AmmoController", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/MethodsRules.py", 
    "first_line": 27, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.battle_control.controllers.consumables.ammo_ctrl.AmmoController.setViewComponents

- Kind: method
- Signature: (self, *components)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.consumables.ammo_ctrl.AmmoController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24647, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/consumables/ammo_ctrl.py", 
    "first_line": 863, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### gui.battle_control.controllers.consumables.ammo_ctrl.AmmoController.shellInAmmo

- Kind: method
- Signature: (self, intCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.consumables.ammo_ctrl.AmmoController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "intCD"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/consumables/ammo_ctrl.py", 
    "first_line": 1291, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.consumables.ammo_ctrl.AmmoController.startControl

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.consumables.ammo_ctrl.AmmoController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/consumables/ammo_ctrl.py", 
    "first_line": 826, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.consumables.ammo_ctrl.AmmoController.stopControl

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.consumables.ammo_ctrl.AmmoController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/consumables/ammo_ctrl.py", 
    "first_line": 829, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.consumables.ammo_ctrl.AmmoController.triggerReloadEffect

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.consumables.ammo_ctrl.AmmoController", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "timeLeft", 
      "baseTime", 
      "directTrigger"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/gui/battle_control/controllers/consumables/ammo_ctrl.py", 
    "first_line": 1228, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.consumables.ammo_ctrl.AmmoController.updateAmmoStates

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.consumables.ammo_ctrl.AmmoController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "ammoStates"
    ], 
    "code_flags": 24643, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/battle_control/controllers/consumables/ammo_ctrl.py", 
    "first_line": 1666, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.consumables.ammo_ctrl.AmmoController.updateForNewSetup

- Kind: method
- Signature: (self, vehicleID, vehicleDescr, shells)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.consumables.ammo_ctrl.AmmoController", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "vehicleID", 
      "vehicleDescr", 
      "shells"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/consumables/ammo_ctrl.py", 
    "first_line": 876, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.consumables.ammo_ctrl.AmmoController.updateShellChangeTime

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.consumables.ammo_ctrl.AmmoController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "forced"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/gui/battle_control/controllers/consumables/ammo_ctrl.py", 
    "first_line": 1636, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.consumables.ammo_ctrl.AmmoController.updateVehicleQuickShellChanger

- Kind: method
- Signature: (self, isActive)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.consumables.ammo_ctrl.AmmoController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "isActive"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/consumables/ammo_ctrl.py", 
    "first_line": 1616, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.consumables.ammo_ctrl.AmmoReplayPlayer

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_AmmoReplayPlayer__onAmmoSettingChanged", 
    "_AmmoReplayPlayer__replayCtrl", 
    "changeSetting", 
    "clear"
  ], 
  "bases": [
    "gui.battle_control.controllers.consumables.ammo_ctrl.AmmoController"
  ]
}

### gui.battle_control.controllers.consumables.ammo_ctrl.AmmoReplayPlayer._AmmoReplayPlayer__onAmmoSettingChanged

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.consumables.ammo_ctrl.AmmoReplayPlayer", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/MethodsRules.py", 
    "first_line": 27, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.battle_control.controllers.consumables.ammo_ctrl.AmmoReplayPlayer.changeSetting

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.consumables.ammo_ctrl.AmmoReplayPlayer", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "intCD", 
      "avatar"
    ], 
    "code_flags": 24643, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/battle_control/controllers/consumables/ammo_ctrl.py", 
    "first_line": 1872, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.consumables.ammo_ctrl.AmmoReplayPlayer.clear

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.consumables.ammo_ctrl.AmmoReplayPlayer", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "leave"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "True"
    ], 
    "filename": "scripts/client/gui/battle_control/controllers/consumables/ammo_ctrl.py", 
    "first_line": 1864, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.consumables.ammo_ctrl.AmmoReplayRecorder

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_AmmoReplayRecorder__changeRecord", 
    "_AmmoReplayRecorder__timeRecord", 
    "changeSetting", 
    "clear", 
    "setGunReloadTime"
  ], 
  "bases": [
    "gui.battle_control.controllers.consumables.ammo_ctrl.AmmoController"
  ]
}

### gui.battle_control.controllers.consumables.ammo_ctrl.AmmoReplayRecorder.changeSetting

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.consumables.ammo_ctrl.AmmoReplayRecorder", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "intCD", 
      "avatar"
    ], 
    "code_flags": 24643, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/battle_control/controllers/consumables/ammo_ctrl.py", 
    "first_line": 1844, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.consumables.ammo_ctrl.AmmoReplayRecorder.clear

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.consumables.ammo_ctrl.AmmoReplayRecorder", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "leave"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "True"
    ], 
    "filename": "scripts/client/gui/battle_control/controllers/consumables/ammo_ctrl.py", 
    "first_line": 1820, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.consumables.ammo_ctrl.AmmoReplayRecorder.setGunReloadTime

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.consumables.ammo_ctrl.AmmoReplayRecorder", 
  "signature_details": {
    "arg_count": 6, 
    "argument_names": [
      "self", 
      "timeLeft", 
      "baseTime", 
      "skipAutoLoader", 
      "ammoStates", 
      "clipTime"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "False", 
      "", 
      ""
    ], 
    "filename": "scripts/client/gui/battle_control/controllers/consumables/ammo_ctrl.py", 
    "first_line": 1826, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.consumables.ammo_ctrl.AmmoShootPossibility

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "ALLOWED", 
    "DENIED", 
    "NOT_DEFINED", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.IntEnum"
  ]
}

### gui.battle_control.controllers.consumables.ammo_ctrl.AmmoStatesROCollection

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
  "attribute_names": [
    "ammoStates", 
    "canChangeVehicleSetting", 
    "canShootValidation", 
    "chargeableBurstAmmoState", 
    "extraShotReloadState", 
    "getAmmoMode", 
    "getShellReloadTimes", 
    "getShootPossibility", 
    "getShotsAmount", 
    "getSpecialReloadMessage", 
    "isReloadingBlocked", 
    "stationaryReloadAmmoState", 
    "temperatureGunAmmoState"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.battle_control.controllers.consumables.ammo_ctrl.AmmoStatesROCollection.ammoStates

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.consumables.ammo_ctrl.AmmoStatesROCollection"
}

### gui.battle_control.controllers.consumables.ammo_ctrl.AmmoStatesROCollection.canChangeVehicleSetting

- Kind: method
- Signature: (self, code)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.consumables.ammo_ctrl.AmmoStatesROCollection", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "code"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/components_states/ammo/collections.py", 
    "first_line": 54, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.consumables.ammo_ctrl.AmmoStatesROCollection.canShootValidation

- Kind: method
- Signature: (self, defaultError)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.consumables.ammo_ctrl.AmmoStatesROCollection", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "defaultError"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/components_states/ammo/collections.py", 
    "first_line": 58, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.consumables.ammo_ctrl.AmmoStatesROCollection.chargeableBurstAmmoState

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.consumables.ammo_ctrl.AmmoStatesROCollection"
}

### gui.battle_control.controllers.consumables.ammo_ctrl.AmmoStatesROCollection.extraShotReloadState

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.consumables.ammo_ctrl.AmmoStatesROCollection"
}

### gui.battle_control.controllers.consumables.ammo_ctrl.AmmoStatesROCollection.getAmmoMode

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.consumables.ammo_ctrl.AmmoStatesROCollection", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/components_states/ammo/collections.py", 
    "first_line": 70, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.consumables.ammo_ctrl.AmmoStatesROCollection.getShellReloadTimes

- Kind: method
- Signature: (self, currShell, shellChangeTime, shells)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.consumables.ammo_ctrl.AmmoStatesROCollection", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "currShell", 
      "shellChangeTime", 
      "shells"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/components_states/ammo/collections.py", 
    "first_line": 90, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.consumables.ammo_ctrl.AmmoStatesROCollection.getShootPossibility

- Kind: method
- Signature: (self, currentShells)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.consumables.ammo_ctrl.AmmoStatesROCollection", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "currentShells"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/components_states/ammo/collections.py", 
    "first_line": 82, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.consumables.ammo_ctrl.AmmoStatesROCollection.getShotsAmount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.consumables.ammo_ctrl.AmmoStatesROCollection", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/components_states/ammo/collections.py", 
    "first_line": 78, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.consumables.ammo_ctrl.AmmoStatesROCollection.getSpecialReloadMessage

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.consumables.ammo_ctrl.AmmoStatesROCollection", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/components_states/ammo/collections.py", 
    "first_line": 66, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.consumables.ammo_ctrl.AmmoStatesROCollection.isReloadingBlocked

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.consumables.ammo_ctrl.AmmoStatesROCollection", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/components_states/ammo/collections.py", 
    "first_line": 50, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.consumables.ammo_ctrl.AmmoStatesROCollection.stationaryReloadAmmoState

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.consumables.ammo_ctrl.AmmoStatesROCollection"
}

### gui.battle_control.controllers.consumables.ammo_ctrl.AmmoStatesROCollection.temperatureGunAmmoState

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.consumables.ammo_ctrl.AmmoStatesROCollection"
}

### gui.battle_control.controllers.consumables.ammo_ctrl.AmmoStatesRWCollection

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "ammoStates", 
    "clear", 
    "getReadOnlyCopy", 
    "setAmmoStates"
  ], 
  "bases": [
    "gui.battle_control.components_states.ammo.collections.AmmoStatesROCollection"
  ]
}

### gui.battle_control.controllers.consumables.ammo_ctrl.AmmoStatesRWCollection.ammoStates

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.consumables.ammo_ctrl.AmmoStatesRWCollection"
}

### gui.battle_control.controllers.consumables.ammo_ctrl.AmmoStatesRWCollection.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.consumables.ammo_ctrl.AmmoStatesRWCollection", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/components_states/ammo/collections.py", 
    "first_line": 112, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.consumables.ammo_ctrl.AmmoStatesRWCollection.getReadOnlyCopy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.consumables.ammo_ctrl.AmmoStatesRWCollection", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/components_states/ammo/collections.py", 
    "first_line": 104, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.consumables.ammo_ctrl.AmmoStatesRWCollection.setAmmoStates

- Kind: method
- Signature: (self, ammoStates)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.consumables.ammo_ctrl.AmmoStatesRWCollection", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "ammoStates"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/components_states/ammo/collections.py", 
    "first_line": 108, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.consumables.ammo_ctrl.AutoReloadingBoostStates

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "CHARGED", 
    "CHARGING", 
    "INAPPLICABLE", 
    "NOT_ACTIVE", 
    "UNAVAILABLE", 
    "WAITING_FOR_START"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### gui.battle_control.controllers.consumables.ammo_ctrl.BATTLE_CTRL_ID

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 76, 
  "attribute_names": [
    "AIMING_SOUNDS_CTRL", 
    "AMMO", 
    "ANONYMIZER_FAKES", 
    "APPEARANCE_CACHE_CTRL", 
    "AREA_MARKER", 
    "ARENA_BORDER", 
    "ARENA_LOAD_PROGRESS", 
    "ARENA_PERIOD", 
    "ARMOR_FLASHLIGHT", 
    "AUTO_SHOOT_CTRL", 
    "AVATAR_PRIVATE_STATS", 
    "BATTLE_FIELD_CTRL", 
    "BATTLE_HINTS", 
    "BATTLE_NOTIFIER", 
    "BATTLE_SPAM_CTRL", 
    "BR_VOIP_CTRL", 
    "CALLOUT", 
    "CHAT_COMMANDS", 
    "COMMENDATIONS_MESSAGES_CTRL", 
    "COMP7_VEHICLE_BAN_CTRL", 
    "COMP7_VOIP_CTRL", 
    "CROSSHAIR", 
    "DEATHZONES", 
    "DEATH_SCREEN_CTRL", 
    "DEBUG", 
    "DOG_TAGS", 
    "DRR_SCALE", 
    "DYN_SQUADS", 
    "EPIC_MISSIONS", 
    "EQUIPMENTS", 
    "FEEDBACK", 
    "FLAG_NOTS", 
    "GAME_MESSAGES_PANEL", 
    "GAME_NOTIFICATIONS", 
    "GAME_RESTRICTIONS_MESSAGES", 
    "GUI", 
    "HIT_DIRECTION", 
    "INGAME_HELP_CTRL", 
    "KILL_CAM_CTRL", 
    "LS_BATTLE_GUI_CTRL", 
    "LS_VOIP_CTRL", 
    "MAPS", 
    "MAP_ZONES_CONTROLLER", 
    "MESSAGES", 
    "MOD", 
    "OBSERVED_VEHICLE_STATE", 
    "OPTIONAL_DEVICES", 
    "OVERRIDE_SETTINGS", 
    "PERKS", 
    "PERSONAL_DEATH_ZONES_GUI_CTRL", 
    "PERSONAL_EFFICIENCY", 
    "PLAYER_GAME_MODE_DATA", 
    "POINTS_OF_INTEREST_CTRL", 
    "PREBATTLE_HIGHLIGHTS", 
    "PREBATTLE_SETUPS_CTRL", 
    "PREBATTLE_SETUP_CTRL", 
    "PREFAB_EFFECTS_AVAILABILITY_CTRL", 
    "PROGRESSION_CTRL", 
    "PROGRESS_TIMER", 
    "QUEST_PROGRESS", 
    "RADAR_CTRL", 
    "REPAIR", 
    "RESPAWN", 
    "SHOTS_RESULT_SOUND", 
    "SOUND_PLAYERS_CTRL", 
    "SPAWN_CTRL", 
    "SPECTATOR", 
    "SPOTTING_INDICATORS_CTRL", 
    "TEAM_BASES", 
    "TEAM_HEALTH_BAR", 
    "VEHICLES_COUNT_CTRL", 
    "VEHICLES_TRACKING_CTRL", 
    "VEHICLE_PASSENGER_CTRL", 
    "VIEW_POINTS", 
    "VSE_HUD_SETTINGS_CTRL", 
    "W2GT_CTRL"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.battle_control.controllers.consumables.ammo_ctrl.BONUS_CAPS

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 193, 
  "attribute_names": [
    "ACHIEVEMENT_CONDITIONS_EXT", 
    "ADDITIONAL_XP_POSTBATTLE", 
    "AFL_ENABLED", 
    "AI_ONLY_VICTORY", 
    "ALLY_STUN_PENALTY", 
    "ALLY_STUN_TEAM_KILL", 
    "ALLY_TEAM_KILL", 
    "ALL_TRACERS_VISIBLE", 
    "ANONYMIZER", 
    "ANONYMIZER_ENEMY_TEAM", 
    "ARENA_COMMANDS", 
    "ARENA_INFO", 
    "AUTOSHOOT_RELAXATION", 
    "AVATAR_QUESTS", 
    "BALANCE_BATTLE_MODIFIERS", 
    "BATTLEROYALE", 
    "BATTLE_NOTIFIER", 
    "BECOME_AN_OBSERVER_AFTER_DEATH", 
    "BOOSTERS", 
    "CLAN_BOOSTERS", 
    "COMMENDATIONS_LIVE_TAGS", 
    "COMMENDATIONS_MESSAGES", 
    "COMMON_CHAT", 
    "COMP7", 
    "COMP7_LIGHT", 
    "CONE_VISIBILITY", 
    "CREDITS", 
    "CREW_IMMUNE_TO_DAMAGE", 
    "CREW_XP", 
    "CUSTOMIZATION_PROGRESSION", 
    "CUSTOM_ALLY_DAMAGE_EFFECT", 
    "CYBERSPORT_RATING", 
    "DAILY_MULTIPLIED_XP", 
    "DAILY_QUESTS", 
    "DAMAGE_VEHICLE", 
    "DEATHZONES", 
    "DEATH_ZONES", 
    "DESTRUCTIBLE_ENTITIES", 
    "DETAILED_XP", 
    "DISABLE_ARENA_REUSE", 
    "DISABLE_ARTY_AIMING_MODE", 
    "DISABLE_AUTO_AIM", 
    "DISABLE_DEFAULT_SIXTH_SENSE", 
    "DISABLE_SNIPER_AIMING_MODE", 
    "DISABLE_TURRET_DETACH", 
    "DISABLE_VISUAL_SCRIPT", 
    "DOG_TAG", 
    "DONT_SHOW_BATTLE_RESULTS_IMMEDIATELY", 
    "DOSSIER_15X15", 
    "DOSSIER_30X30", 
    "DOSSIER_7X7", 
    "DOSSIER_ACHIEVEMENTS", 
    "DOSSIER_ACHIEVEMENTS_15X15", 
    "DOSSIER_ACHIEVEMENTS_7X7", 
    "DOSSIER_ACHIEVEMENTS_EPIC_BATTLE", 
    "DOSSIER_ACHIEVEMENTS_FALLOUT", 
    "DOSSIER_ACHIEVEMENTS_RANKED15X15", 
    "DOSSIER_ACHIEVEMENTS_RATED7X7", 
    "DOSSIER_ACHIEVEMENTS_SORTIE", 
    "DOSSIER_CLAN", 
    "DOSSIER_EPIC_BATTLE", 
    "DOSSIER_FALLOUT", 
    "DOSSIER_FORT_BATTLE", 
    "DOSSIER_GLOBAL_MAP", 
    "DOSSIER_KILL_LIST", 
    "DOSSIER_MARKS_ON_GUN", 
    "DOSSIER_MARK_OF_MASTERY", 
    "DOSSIER_MAX15X15", 
    "DOSSIER_MAX30X30", 
    "DOSSIER_MAX7X7", 
    "DOSSIER_MAXFALLOUT", 
    "DOSSIER_MAXFORTBATTLE", 
    "DOSSIER_MAXRANKED", 
    "DOSSIER_MAXRATED7X7", 
    "DOSSIER_MAXSORTIE", 
    "DOSSIER_MAX_EPIC_BATTLE", 
    "DOSSIER_RANKED", 
    "DOSSIER_RATED7X7", 
    "DOSSIER_SORTIE", 
    "DOSSIER_TOTAL", 
    "DYN_SQUADS", 
    "EPIC", 
    "EVENT_BOOSTERS", 
    "EXTENDED_SPG_MECHANICS", 
    "EXTERNAL_WINNER_PROCESSOR", 
    "FAIRPLAY", 
    "FLAG_MECHANICS", 
    "FOLLOW_WINNER", 
    "FORCE_AI", 
    "FORCE_DROWN", 
    "FORT_BATTLE", 
    "FREE_AMMO", 
    "FREE_BATTLE_RESOURCES", 
    "FREE_XP", 
    "GRINCH", 
    "HEALTH_BROADCAST", 
    "HIGHLIGHT_BOTS_AS_PLAYERS_IN_BC", 
    "HOLIDAY_OPS_BONUSES", 
    "INFINITE_AMMO", 
    "INTERACTIVE_STATS", 
    "IN_BATTLE_UPGRADES", 
    "IN_BATTLE_XP", 
    "LASER_SIGHT", 
    "LAST_STAND", 
    "LIFT_OVER", 
    "LOG_ALL_VEHICLES", 
    "LOOT", 
    "LOOT_DROP", 
    "MAPBOX", 
    "MATCHMAKER_STATS", 
    "META", 
    "MULTITEAMS", 
    "NOVICE_STATS", 
    "NO_ALLY_DAMAGE", 
    "NO_ART_PREPARATION", 
    "NO_EMPTY_VITAL_HISTORY", 
    "NO_PREBATTLE_MARKERS", 
    "NO_PREFAB_EFFECTS", 
    "NO_RECONNECT", 
    "NO_REMOVE_RENTED_STYLE", 
    "OBSERVER_INFO", 
    "OBSERVER_SEES_ALL", 
    "OVERRIDE_BONUS_CAPS", 
    "OVERTIME_MECHANIC", 
    "PET_SYSTEM_BONUSES", 
    "PIGGY_BANK_CREDITS", 
    "PIGGY_BANK_FREE_XP", 
    "PLAYER_RANK_MECHANICS", 
    "PLAYER_SATISFACTION_RATING", 
    "POINTS_OF_INTEREST", 
    "PREM_CREDITS", 
    "PREM_DYN_CURRENCIES", 
    "PREM_QUESTS", 
    "PREM_SQUAD_CREDITS", 
    "PREM_TMEN_XP", 
    "PREM_VEHICLE", 
    "PREM_XP", 
    "PRESTIGE_SYSTEM", 
    "PRESTIGE_SYSTEM_HUD", 
    "PRE_BATTLE_HIGHLIGHTS", 
    "PROTECTION_ZONE", 
    "QUESTS", 
    "RADAR", 
    "RAGE_MECHANICS", 
    "RANKED", 
    "RANSOM_IN", 
    "RANSOM_OUT", 
    "RECOVERY_MECHANIC", 
    "REFSYSTEM_20_BONUS", 
    "REF_SYSTEM_BONUS", 
    "RENT_BATTLES_COUNTED", 
    "REPAIR_MECHANICS", 
    "RESOURCE_POINTS", 
    "RESPAWN", 
    "RESULTS", 
    "REWARD_FOR_ACHIEVEMENT", 
    "RIGGED_BATTLE_PENALTY", 
    "ROLE_SYSTEM", 
    "RTS_COMPONENT", 
    "SAFE_TO_LEAVE", 
    "SECTOR_MECHANICS", 
    "SERVER_REPLAY", 
    "SPAM_PROTECTION", 
    "SPAWN_KEY_POINTS", 
    "SQUADS", 
    "SQUAD_MULTITEAMS", 
    "SQUAD_XP", 
    "STAT_TRACKERS_STATS", 
    "STEP_REPAIR_MECHANIC", 
    "SUPPORT_AI", 
    "SWITCH_SETUPS", 
    "TEAM_HEALTH_BAR", 
    "TKILL_RATING", 
    "TRIGGERS", 
    "VEHICLES_AREA_MARKER", 
    "VEHICLES_SPAWN_LIST_STORAGE", 
    "VEHICLE_IN_BATTLE_SELECTION", 
    "VEHICLE_NO_DAMAGE_FROM_STATICS", 
    "VEHICLE_REMOVAL", 
    "VICTORY_DEFEAT_MESSAGE", 
    "VISION_OVERRIDE", 
    "VPP_MODIFICATIONS", 
    "W2GT", 
    "WIN_POINTS_MECHANICS", 
    "WOT_PLUS_PRO_BOOST", 
    "XP", 
    "_ARENA_BONUS_TYPE_CAPS__RULES", 
    "_typeToCaps", 
    "check", 
    "checkAll", 
    "checkAny", 
    "get", 
    "init"
  ], 
  "bases": []
}

### gui.battle_control.controllers.consumables.ammo_ctrl.BONUS_CAPS.check

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.consumables.ammo_ctrl.BONUS_CAPS", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/arena_bonus_type_caps.py", 
    "first_line": 442, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.consumables.ammo_ctrl.BONUS_CAPS.checkAll

- Kind: method
- Signature: (arenaBonusType, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.consumables.ammo_ctrl.BONUS_CAPS", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "arenaBonusType"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "scripts/common/arena_bonus_type_caps.py", 
    "first_line": 471, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.battle_control.controllers.consumables.ammo_ctrl.BONUS_CAPS.checkAny

- Kind: method
- Signature: (arenaBonusType, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.consumables.ammo_ctrl.BONUS_CAPS", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "arenaBonusType"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "scripts/common/arena_bonus_type_caps.py", 
    "first_line": 459, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.battle_control.controllers.consumables.ammo_ctrl.BONUS_CAPS.get

- Kind: method
- Signature: (arenaBonusType, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.consumables.ammo_ctrl.BONUS_CAPS", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "arenaBonusType"
    ], 
    "code_flags": 16459, 
    "defaults": [], 
    "filename": "scripts/common/arena_bonus_type_caps.py", 
    "first_line": 449, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

### gui.battle_control.controllers.consumables.ammo_ctrl.BONUS_CAPS.init

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.consumables.ammo_ctrl.BONUS_CAPS", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/arena_bonus_type_caps.py", 
    "first_line": 434, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.consumables.ammo_ctrl.CANT_SHOOT_ERROR

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "CHARGE_SHOT_BLOCKING", 
    "EMPTY_AUTO_CLIP", 
    "EMPTY_CLIP", 
    "GUN_OVERHEATED", 
    "LOW_CHARGE_SHOT_BLOCKING", 
    "NO_AMMO", 
    "RELOADING", 
    "UNDEFINED", 
    "WAITING"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.battle_control.controllers.consumables.ammo_ctrl.CONST_CONTAINER

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "ALL", 
    "_CONST_CONTAINER__doInit", 
    "_CONST_CONTAINER__keyByValue", 
    "getIterator", 
    "getKeyByValue", 
    "hasKey", 
    "hasValue"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.battle_control.controllers.consumables.ammo_ctrl.CONST_CONTAINER.ALL

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.consumables.ammo_ctrl.CONST_CONTAINER", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/shared_utils/__init__.py", 
    "first_line": 217, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.consumables.ammo_ctrl.CONST_CONTAINER._CONST_CONTAINER__doInit

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.consumables.ammo_ctrl.CONST_CONTAINER", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/shared_utils/__init__.py", 
    "first_line": 221, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.consumables.ammo_ctrl.CONST_CONTAINER.getIterator

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.consumables.ammo_ctrl.CONST_CONTAINER", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16483, 
    "defaults": [], 
    "filename": "scripts/client_common/shared_utils/__init__.py", 
    "first_line": 190, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.consumables.ammo_ctrl.CONST_CONTAINER.getKeyByValue

- Kind: method
- Signature: (cls, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.consumables.ammo_ctrl.CONST_CONTAINER", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/shared_utils/__init__.py", 
    "first_line": 202, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.consumables.ammo_ctrl.CONST_CONTAINER.hasKey

- Kind: method
- Signature: (cls, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.consumables.ammo_ctrl.CONST_CONTAINER", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "key"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/shared_utils/__init__.py", 
    "first_line": 207, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.consumables.ammo_ctrl.CONST_CONTAINER.hasValue

- Kind: method
- Signature: (cls, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.consumables.ammo_ctrl.CONST_CONTAINER", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/shared_utils/__init__.py", 
    "first_line": 211, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.consumables.ammo_ctrl.ExtraShotClipStates

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "EXTRA_FULL_RELOAD", 
    "FULL_RELOAD_WITH_EXTRA_TIME", 
    "NONE"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.battle_control.controllers.consumables.ammo_ctrl.IAmmoListener

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "handleAmmoKey", 
    "isActive", 
    "setCurrentShellCD", 
    "setNextShellCD"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.battle_control.controllers.consumables.ammo_ctrl.IAmmoListener.handleAmmoKey

- Kind: method
- Signature: (self, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.consumables.ammo_ctrl.IAmmoListener", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "key"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/consumables/ammo_ctrl.py", 
    "first_line": 309, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.consumables.ammo_ctrl.IAmmoListener.isActive

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.consumables.ammo_ctrl.IAmmoListener"
}

### gui.battle_control.controllers.consumables.ammo_ctrl.IAmmoListener.setCurrentShellCD

- Kind: method
- Signature: (self, shellCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.consumables.ammo_ctrl.IAmmoListener", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "shellCD"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/consumables/ammo_ctrl.py", 
    "first_line": 313, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.consumables.ammo_ctrl.IAmmoListener.setNextShellCD

- Kind: method
- Signature: (self, shellCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.consumables.ammo_ctrl.IAmmoListener", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "shellCD"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/consumables/ammo_ctrl.py", 
    "first_line": 317, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.consumables.ammo_ctrl.IBattleSessionProvider

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 38, 
  "attribute_names": [
    "addArenaCtrl", 
    "addHitDirection", 
    "addViewComponent", 
    "arenaVisitor", 
    "battleCache", 
    "dynamic", 
    "exit", 
    "getArenaDP", 
    "getCtx", 
    "getExitResult", 
    "handleContexChatCommand", 
    "handleShortcutChatCommand", 
    "invalidateVehicleState", 
    "invitations", 
    "isReplayPlaying", 
    "movingToRespawnBase", 
    "onBattleSessionStart", 
    "onBattleSessionStop", 
    "onUpdateObservedVehicleData", 
    "registerViewComponents", 
    "registerViewComponentsCtrl", 
    "removeArenaCtrl", 
    "removeViewComponent", 
    "repairPointAction", 
    "sendRequest", 
    "setPlayerVehicle", 
    "setVehicleHealth", 
    "shared", 
    "start", 
    "startVehicleVisual", 
    "stop", 
    "stopVehicleVisual", 
    "switchToPostmortem", 
    "switchVehicle", 
    "updateAvatarPrivateStats", 
    "updateObservedVehicleData", 
    "updateVehicleEffects", 
    "updateVehicleQuickShellChanger"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.battle_control.controllers.consumables.ammo_ctrl.IBattleSessionProvider.addArenaCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.consumables.ammo_ctrl.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "controller"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1018, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.consumables.ammo_ctrl.IBattleSessionProvider.addHitDirection

- Kind: method
- Signature: (self, hitDirYaw, attackerID, damage, isBlocked, critFlags, isHighExplosive, damagedID, attackReasonID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.consumables.ammo_ctrl.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 9, 
    "argument_names": [
      "self", 
      "hitDirYaw", 
      "attackerID", 
      "damage", 
      "isBlocked", 
      "critFlags", 
      "isHighExplosive", 
      "damagedID", 
      "attackReasonID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1087, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.consumables.ammo_ctrl.IBattleSessionProvider.addViewComponent

- Kind: method
- Signature: (self, componentID, component, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.consumables.ammo_ctrl.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "componentID", 
      "component"
    ], 
    "code_flags": 16459, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1034, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

### gui.battle_control.controllers.consumables.ammo_ctrl.IBattleSessionProvider.arenaVisitor

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.consumables.ammo_ctrl.IBattleSessionProvider"
}

### gui.battle_control.controllers.consumables.ammo_ctrl.IBattleSessionProvider.battleCache

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.consumables.ammo_ctrl.IBattleSessionProvider"
}

### gui.battle_control.controllers.consumables.ammo_ctrl.IBattleSessionProvider.dynamic

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.consumables.ammo_ctrl.IBattleSessionProvider"
}

### gui.battle_control.controllers.consumables.ammo_ctrl.IBattleSessionProvider.exit

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.consumables.ammo_ctrl.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1046, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.consumables.ammo_ctrl.IBattleSessionProvider.getArenaDP

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.consumables.ammo_ctrl.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1014, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.consumables.ammo_ctrl.IBattleSessionProvider.getCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.consumables.ammo_ctrl.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 998, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.consumables.ammo_ctrl.IBattleSessionProvider.getExitResult

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.consumables.ammo_ctrl.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1042, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.consumables.ammo_ctrl.IBattleSessionProvider.handleContexChatCommand

- Kind: method
- Signature: (self, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.consumables.ammo_ctrl.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "key"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1104, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.consumables.ammo_ctrl.IBattleSessionProvider.handleShortcutChatCommand

- Kind: method
- Signature: (self, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.consumables.ammo_ctrl.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "key"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1100, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.consumables.ammo_ctrl.IBattleSessionProvider.invalidateVehicleState

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.consumables.ammo_ctrl.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "state", 
      "value", 
      "vehicleID"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "0"
    ], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1071, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.consumables.ammo_ctrl.IBattleSessionProvider.invitations

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.consumables.ammo_ctrl.IBattleSessionProvider"
}

### gui.battle_control.controllers.consumables.ammo_ctrl.IBattleSessionProvider.isReplayPlaying

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.consumables.ammo_ctrl.IBattleSessionProvider"
}

### gui.battle_control.controllers.consumables.ammo_ctrl.IBattleSessionProvider.movingToRespawnBase

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.consumables.ammo_ctrl.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicle"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1067, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.consumables.ammo_ctrl.IBattleSessionProvider.registerViewComponents

- Kind: method
- Signature: (self, *data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.consumables.ammo_ctrl.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1030, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### gui.battle_control.controllers.consumables.ammo_ctrl.IBattleSessionProvider.registerViewComponentsCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.consumables.ammo_ctrl.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "controller"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1026, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.consumables.ammo_ctrl.IBattleSessionProvider.removeArenaCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.consumables.ammo_ctrl.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "controller"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1022, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.consumables.ammo_ctrl.IBattleSessionProvider.removeViewComponent

- Kind: method
- Signature: (self, componentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.consumables.ammo_ctrl.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "componentID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1038, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.consumables.ammo_ctrl.IBattleSessionProvider.repairPointAction

- Kind: method
- Signature: (self, repairPointIndex, action, nextActionTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.consumables.ammo_ctrl.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "repairPointIndex", 
      "action", 
      "nextActionTime"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1079, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.consumables.ammo_ctrl.IBattleSessionProvider.sendRequest

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.consumables.ammo_ctrl.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "ctx", 
      "callback", 
      "allowDelay"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1002, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.consumables.ammo_ctrl.IBattleSessionProvider.setPlayerVehicle

- Kind: method
- Signature: (self, vID, vDesc)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.consumables.ammo_ctrl.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "vID", 
      "vDesc"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1006, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.consumables.ammo_ctrl.IBattleSessionProvider.setVehicleHealth

- Kind: method
- Signature: (self, isPlayerVehicle, vehicleID, newHealth, attackerID, attackReasonID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.consumables.ammo_ctrl.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 6, 
    "argument_names": [
      "self", 
      "isPlayerVehicle", 
      "vehicleID", 
      "newHealth", 
      "attackerID", 
      "attackReasonID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1075, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.consumables.ammo_ctrl.IBattleSessionProvider.shared

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.consumables.ammo_ctrl.IBattleSessionProvider"
}

### gui.battle_control.controllers.consumables.ammo_ctrl.IBattleSessionProvider.start

- Kind: method
- Signature: (self, setup)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.consumables.ammo_ctrl.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "setup"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1051, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.consumables.ammo_ctrl.IBattleSessionProvider.startVehicleVisual

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.consumables.ammo_ctrl.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "vProxy", 
      "isImmediate"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1092, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.consumables.ammo_ctrl.IBattleSessionProvider.stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.consumables.ammo_ctrl.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1055, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.consumables.ammo_ctrl.IBattleSessionProvider.stopVehicleVisual

- Kind: method
- Signature: (self, vehicleID, isPlayerVehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.consumables.ammo_ctrl.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "vehicleID", 
      "isPlayerVehicle"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1096, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.consumables.ammo_ctrl.IBattleSessionProvider.switchToPostmortem

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.consumables.ammo_ctrl.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "noRespawnPossible", 
      "respawnAvailable"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "True", 
      "False"
    ], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1059, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.consumables.ammo_ctrl.IBattleSessionProvider.switchVehicle

- Kind: method
- Signature: (self, vehicleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.consumables.ammo_ctrl.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicleID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1010, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.consumables.ammo_ctrl.IBattleSessionProvider.updateAvatarPrivateStats

- Kind: method
- Signature: (self, stats)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.consumables.ammo_ctrl.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "stats"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1083, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.consumables.ammo_ctrl.IBattleSessionProvider.updateObservedVehicleData

- Kind: method
- Signature: (self, vID, extraData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.consumables.ammo_ctrl.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "vID", 
      "extraData"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1112, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.consumables.ammo_ctrl.IBattleSessionProvider.updateVehicleEffects

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.consumables.ammo_ctrl.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicle"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1108, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.consumables.ammo_ctrl.IBattleSessionProvider.updateVehicleQuickShellChanger

- Kind: method
- Signature: (self, isActive)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.consumables.ammo_ctrl.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "isActive"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1063, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.consumables.ammo_ctrl.IGunReloadingSnapshot

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "clear", 
    "getActualValue", 
    "getBaseValue", 
    "isReloading", 
    "isReloadingFinished"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.battle_control.controllers.consumables.ammo_ctrl.IGunReloadingSnapshot.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.consumables.ammo_ctrl.IGunReloadingSnapshot", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/consumables/ammo_ctrl.py", 
    "first_line": 326, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.consumables.ammo_ctrl.IGunReloadingSnapshot.getActualValue

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.consumables.ammo_ctrl.IGunReloadingSnapshot", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/consumables/ammo_ctrl.py", 
    "first_line": 336, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.consumables.ammo_ctrl.IGunReloadingSnapshot.getBaseValue

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.consumables.ammo_ctrl.IGunReloadingSnapshot", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/consumables/ammo_ctrl.py", 
    "first_line": 342, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.consumables.ammo_ctrl.IGunReloadingSnapshot.isReloading

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.consumables.ammo_ctrl.IGunReloadingSnapshot", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/consumables/ammo_ctrl.py", 
    "first_line": 330, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.consumables.ammo_ctrl.IGunReloadingSnapshot.isReloadingFinished

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.consumables.ammo_ctrl.IGunReloadingSnapshot", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/consumables/ammo_ctrl.py", 
    "first_line": 348, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.consumables.ammo_ctrl.IGunReloadingState

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "getSnapshot", 
    "startPredictedReloading", 
    "stopPredicateReloading"
  ], 
  "bases": [
    "gui.battle_control.controllers.consumables.ammo_ctrl.IGunReloadingSnapshot"
  ]
}

### gui.battle_control.controllers.consumables.ammo_ctrl.IGunReloadingState.getSnapshot

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.consumables.ammo_ctrl.IGunReloadingState", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/consumables/ammo_ctrl.py", 
    "first_line": 356, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.consumables.ammo_ctrl.IGunReloadingState.startPredictedReloading

- Kind: method
- Signature: (self, usePrediction, gunSettings)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.consumables.ammo_ctrl.IGunReloadingState", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "usePrediction", 
      "gunSettings"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/consumables/ammo_ctrl.py", 
    "first_line": 362, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.consumables.ammo_ctrl.IGunReloadingState.stopPredicateReloading

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.consumables.ammo_ctrl.IGunReloadingState", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/consumables/ammo_ctrl.py", 
    "first_line": 365, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.consumables.ammo_ctrl.KPI

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 19, 
  "attribute_names": [
    "Name", 
    "Type", 
    "_KPI__isDebuff", 
    "_KPI__isSituational", 
    "_KPI__name", 
    "_KPI__specValue", 
    "_KPI__type", 
    "_KPI__value", 
    "_KPI__vehicleTypes", 
    "getDescriptionR", 
    "getLongDescriptionR", 
    "isDebuff", 
    "isPositive", 
    "name", 
    "situational", 
    "specValue", 
    "type", 
    "value", 
    "vehicleTypes"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.battle_control.controllers.consumables.ammo_ctrl.KPI.getDescriptionR

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.consumables.ammo_ctrl.KPI", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/__init__.py", 
    "first_line": 617, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.consumables.ammo_ctrl.KPI.getLongDescriptionR

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.consumables.ammo_ctrl.KPI", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/__init__.py", 
    "first_line": 623, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.consumables.ammo_ctrl.KPI.isDebuff

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.consumables.ammo_ctrl.KPI"
}

### gui.battle_control.controllers.consumables.ammo_ctrl.KPI.isPositive

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.consumables.ammo_ctrl.KPI"
}

### gui.battle_control.controllers.consumables.ammo_ctrl.KPI.name

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.consumables.ammo_ctrl.KPI"
}

### gui.battle_control.controllers.consumables.ammo_ctrl.KPI.situational

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.consumables.ammo_ctrl.KPI"
}

### gui.battle_control.controllers.consumables.ammo_ctrl.KPI.specValue

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.consumables.ammo_ctrl.KPI"
}

### gui.battle_control.controllers.consumables.ammo_ctrl.KPI.type

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.consumables.ammo_ctrl.KPI"
}

### gui.battle_control.controllers.consumables.ammo_ctrl.KPI.value

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.consumables.ammo_ctrl.KPI"
}

### gui.battle_control.controllers.consumables.ammo_ctrl.KPI.vehicleTypes

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.consumables.ammo_ctrl.KPI"
}

### gui.battle_control.controllers.consumables.ammo_ctrl.LOG_CODEPOINT_WARNING

- Kind: function
- Signature: (*kargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 81991, 
    "defaults": [], 
    "filename": "scripts/common/debug_utils.py", 
    "first_line": 251, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### gui.battle_control.controllers.consumables.ammo_ctrl.LOG_ERROR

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

### gui.battle_control.controllers.consumables.ammo_ctrl.MethodsRules

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "clear", 
    "delay", 
    "delayable", 
    "isDelayerProcessed", 
    "isSkipable", 
    "processDelayer", 
    "skip", 
    "skipListenerNotification"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.battle_control.controllers.consumables.ammo_ctrl.MethodsRules.clear

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.consumables.ammo_ctrl.MethodsRules", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "leave"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "True"
    ], 
    "filename": "scripts/client/gui/shared/utils/MethodsRules.py", 
    "first_line": 63, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.consumables.ammo_ctrl.MethodsRules.delay

- Kind: method
- Signature: (self, delayerName, notification, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.consumables.ammo_ctrl.MethodsRules", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "delayerName", 
      "notification"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/MethodsRules.py", 
    "first_line": 88, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.battle_control.controllers.consumables.ammo_ctrl.MethodsRules.isDelayerProcessed

- Kind: method
- Signature: (self, delayerName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.consumables.ammo_ctrl.MethodsRules", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "delayerName"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/MethodsRules.py", 
    "first_line": 78, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.consumables.ammo_ctrl.MethodsRules.isSkipable

- Kind: method
- Signature: (self, listener)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.consumables.ammo_ctrl.MethodsRules", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "listener"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/MethodsRules.py", 
    "first_line": 75, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.consumables.ammo_ctrl.MethodsRules.processDelayer

- Kind: method
- Signature: (self, delayerName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.consumables.ammo_ctrl.MethodsRules", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "delayerName"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/MethodsRules.py", 
    "first_line": 96, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.consumables.ammo_ctrl.MethodsRules.skip

- Kind: method
- Signature: (self, listener)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.consumables.ammo_ctrl.MethodsRules", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "listener"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/MethodsRules.py", 
    "first_line": 81, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.consumables.ammo_ctrl.MethodsRules.skipListenerNotification

- Kind: method
- Signature: (self, wrapper)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.consumables.ammo_ctrl.MethodsRules", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "wrapper"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/MethodsRules.py", 
    "first_line": 72, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.consumables.ammo_ctrl.ReloadEffectStrategy

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 15, 
  "attribute_names": [
    "_ReloadEffectStrategy__currentReloadEffect", 
    "_ReloadEffectStrategy__gunReloadEffect", 
    "_ReloadEffectStrategy__intuitionReloadEffect", 
    "_ReloadEffectStrategy__reloadInProgress", 
    "_ReloadEffectStrategy__reloadStartEffect", 
    "_ReloadEffectStrategy__sessionProvider", 
    "getGunReloadType", 
    "getRelloadEffect", 
    "onAmmoStatesInfoUpdate", 
    "onClipLoad", 
    "reloadEnd", 
    "shotFail", 
    "start", 
    "stop", 
    "updateReloadTime"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.battle_control.controllers.consumables.ammo_ctrl.ReloadEffectStrategy._ReloadEffectStrategy__reloadStartEffect

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.consumables.ammo_ctrl.ReloadEffectStrategy", 
  "signature_details": {
    "arg_count": 6, 
    "argument_names": [
      "self", 
      "timeLeft", 
      "clipCapacity", 
      "reloadFromStart", 
      "ammoStatesInfo", 
      "directTrigger"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/ReloadEffect.py", 
    "first_line": 1351, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.consumables.ammo_ctrl.ReloadEffectStrategy.getGunReloadType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.consumables.ammo_ctrl.ReloadEffectStrategy", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/ReloadEffect.py", 
    "first_line": 1336, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.consumables.ammo_ctrl.ReloadEffectStrategy.getRelloadEffect

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.consumables.ammo_ctrl.ReloadEffectStrategy", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/ReloadEffect.py", 
    "first_line": 1342, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.consumables.ammo_ctrl.ReloadEffectStrategy.onAmmoStatesInfoUpdate

- Kind: method
- Signature: (self, ammoStatesInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.consumables.ammo_ctrl.ReloadEffectStrategy", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "ammoStatesInfo"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/ReloadEffect.py", 
    "first_line": 1339, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.consumables.ammo_ctrl.ReloadEffectStrategy.onClipLoad

- Kind: method
- Signature: (self, timeLeft, shellsInClip, lastShell, canBeFull)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.consumables.ammo_ctrl.ReloadEffectStrategy", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "timeLeft", 
      "shellsInClip", 
      "lastShell", 
      "canBeFull"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/ReloadEffect.py", 
    "first_line": 1319, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.consumables.ammo_ctrl.ReloadEffectStrategy.reloadEnd

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.consumables.ammo_ctrl.ReloadEffectStrategy", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/ReloadEffect.py", 
    "first_line": 1331, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.consumables.ammo_ctrl.ReloadEffectStrategy.shotFail

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.consumables.ammo_ctrl.ReloadEffectStrategy", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/ReloadEffect.py", 
    "first_line": 1327, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.consumables.ammo_ctrl.ReloadEffectStrategy.start

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.consumables.ammo_ctrl.ReloadEffectStrategy", 
  "signature_details": {
    "arg_count": 6, 
    "argument_names": [
      "self", 
      "timeLeft", 
      "baseTime", 
      "clipCapacity", 
      "ammoStatesInfo", 
      "directTrigger"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/ReloadEffect.py", 
    "first_line": 1308, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.consumables.ammo_ctrl.ReloadEffectStrategy.stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.consumables.ammo_ctrl.ReloadEffectStrategy", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/ReloadEffect.py", 
    "first_line": 1313, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.consumables.ammo_ctrl.ReloadEffectStrategy.updateReloadTime

- Kind: method
- Signature: (self, timeLeft, shellCount, lastShell, canBeFull)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.consumables.ammo_ctrl.ReloadEffectStrategy", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "timeLeft", 
      "shellCount", 
      "lastShell", 
      "canBeFull"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/ReloadEffect.py", 
    "first_line": 1323, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.consumables.ammo_ctrl.ReloadRestriction

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "CYCLE_RELOAD", 
    "NON_CYCLIC_TAGS", 
    "OTHER_RELOAD", 
    "getBy"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.battle_control.controllers.consumables.ammo_ctrl.ReloadRestriction.getBy

- Kind: method
- Signature: (cls, vehTypeDescr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.consumables.ammo_ctrl.ReloadRestriction", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "vehTypeDescr"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/constants.py", 
    "first_line": 5260, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.consumables.ammo_ctrl.ReloadingTimeSnapshot

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 15, 
  "attribute_names": [
    "_ReloadingTimeSnapshot__getTimePassedFrom", 
    "_actualTime", 
    "_baseTime", 
    "_isReloadingBlocked", 
    "_startTime", 
    "_updateTime", 
    "_waitReloadingStartResponse", 
    "clear", 
    "getActualValue", 
    "getBaseValue", 
    "getTimeLeft", 
    "getTimePassed", 
    "isReloading", 
    "isReloadingBlocked", 
    "isReloadingFinished"
  ], 
  "bases": [
    "gui.battle_control.controllers.consumables.ammo_ctrl.IGunReloadingSnapshot"
  ]
}

### gui.battle_control.controllers.consumables.ammo_ctrl.ReloadingTimeSnapshot._ReloadingTimeSnapshot__getTimePassedFrom

- Kind: method
- Signature: (self, specifiedTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.consumables.ammo_ctrl.ReloadingTimeSnapshot", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "specifiedTime"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/consumables/ammo_ctrl.py", 
    "first_line": 446, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.consumables.ammo_ctrl.ReloadingTimeSnapshot.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.consumables.ammo_ctrl.ReloadingTimeSnapshot", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/consumables/ammo_ctrl.py", 
    "first_line": 395, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.consumables.ammo_ctrl.ReloadingTimeSnapshot.getActualValue

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.consumables.ammo_ctrl.ReloadingTimeSnapshot", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/consumables/ammo_ctrl.py", 
    "first_line": 421, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.consumables.ammo_ctrl.ReloadingTimeSnapshot.getBaseValue

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.consumables.ammo_ctrl.ReloadingTimeSnapshot", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/consumables/ammo_ctrl.py", 
    "first_line": 424, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.consumables.ammo_ctrl.ReloadingTimeSnapshot.getTimeLeft

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.consumables.ammo_ctrl.ReloadingTimeSnapshot", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/consumables/ammo_ctrl.py", 
    "first_line": 437, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.consumables.ammo_ctrl.ReloadingTimeSnapshot.getTimePassed

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.consumables.ammo_ctrl.ReloadingTimeSnapshot", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/consumables/ammo_ctrl.py", 
    "first_line": 427, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.consumables.ammo_ctrl.ReloadingTimeSnapshot.isReloading

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.consumables.ammo_ctrl.ReloadingTimeSnapshot", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/consumables/ammo_ctrl.py", 
    "first_line": 402, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.consumables.ammo_ctrl.ReloadingTimeSnapshot.isReloadingBlocked

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.consumables.ammo_ctrl.ReloadingTimeSnapshot", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/consumables/ammo_ctrl.py", 
    "first_line": 418, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.consumables.ammo_ctrl.ReloadingTimeSnapshot.isReloadingFinished

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.consumables.ammo_ctrl.ReloadingTimeSnapshot", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/consumables/ammo_ctrl.py", 
    "first_line": 410, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.consumables.ammo_ctrl.ReloadingTimeState

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "getSnapshot", 
    "setReloadingBlock", 
    "setTimes", 
    "startPredictedReloading", 
    "stopPredicateReloading"
  ], 
  "bases": [
    "gui.battle_control.controllers.consumables.ammo_ctrl.ReloadingTimeSnapshot", 
    "gui.battle_control.controllers.consumables.ammo_ctrl.IGunReloadingState"
  ]
}

### gui.battle_control.controllers.consumables.ammo_ctrl.ReloadingTimeState.getSnapshot

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.consumables.ammo_ctrl.ReloadingTimeState", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/consumables/ammo_ctrl.py", 
    "first_line": 455, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.consumables.ammo_ctrl.ReloadingTimeState.setReloadingBlock

- Kind: method
- Signature: (self, isReloadingBlocked)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.consumables.ammo_ctrl.ReloadingTimeState", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "isReloadingBlocked"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/consumables/ammo_ctrl.py", 
    "first_line": 466, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.consumables.ammo_ctrl.ReloadingTimeState.setTimes

- Kind: method
- Signature: (self, actualTime, baseTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.consumables.ammo_ctrl.ReloadingTimeState", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "actualTime", 
      "baseTime"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/consumables/ammo_ctrl.py", 
    "first_line": 472, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.consumables.ammo_ctrl.ReloadingTimeState.startPredictedReloading

- Kind: method
- Signature: (self, usePrediction, gunSettings)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.consumables.ammo_ctrl.ReloadingTimeState", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "usePrediction", 
      "gunSettings"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/consumables/ammo_ctrl.py", 
    "first_line": 463, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.consumables.ammo_ctrl.ReloadingTimeState.stopPredicateReloading

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.consumables.ammo_ctrl.ReloadingTimeState", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/consumables/ammo_ctrl.py", 
    "first_line": 469, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.consumables.ammo_ctrl.ReprInjector

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "simple", 
    "withParent"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.battle_control.controllers.consumables.ammo_ctrl.ReprInjector.simple

- Kind: method
- Signature: (cls, *argNames)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.consumables.ammo_ctrl.ReprInjector", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/decorators.py", 
    "first_line": 180, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### gui.battle_control.controllers.consumables.ammo_ctrl.ReprInjector.withParent

- Kind: method
- Signature: (cls, *argNames)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.consumables.ammo_ctrl.ReprInjector", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/decorators.py", 
    "first_line": 174, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### gui.battle_control.controllers.consumables.ammo_ctrl.SHELL_QUANTITY_UNKNOWN

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### gui.battle_control.controllers.consumables.ammo_ctrl.SHELL_SET_RESULT

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "ADDED", 
    "CASSETTE_RELOAD", 
    "CURRENT", 
    "UNDEFINED", 
    "UPDATED"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.battle_control.controllers.consumables.ammo_ctrl.STATIONARY_RELOAD_STATE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "FINISHING", 
    "FIXING_GUN", 
    "IDLE", 
    "PREPARING", 
    "RELOADING", 
    "TO_RELOADING_STATES", 
    "TRANSITION_STATES", 
    "toString"
  ], 
  "bases": []
}

### gui.battle_control.controllers.consumables.ammo_ctrl.STATIONARY_RELOAD_STATE.toString

- Kind: method
- Signature: (cls, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.consumables.ammo_ctrl.STATIONARY_RELOAD_STATE", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "value"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/constants.py", 
    "first_line": 6145, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.consumables.ammo_ctrl.StationaryReloadAmmoState

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "_StationaryReloadAmmoState__sessionProvider", 
    "fromComponentStatus", 
    "getShootPossibility", 
    "getSpecialReloadMessage", 
    "isReloadingBlocked", 
    "stationaryBaseTime", 
    "stationaryReloadState", 
    "stationaryTimeLeft"
  ], 
  "bases": [
    "gui.battle_control.components_states.ammo.states.DefaultComponentAmmoState"
  ]
}

### gui.battle_control.controllers.consumables.ammo_ctrl.StationaryReloadAmmoState.fromComponentStatus

- Kind: method
- Signature: (cls, status)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.consumables.ammo_ctrl.StationaryReloadAmmoState", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "status"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/StationaryReloadController.py", 
    "first_line": 52, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.consumables.ammo_ctrl.StationaryReloadAmmoState.getShootPossibility

- Kind: method
- Signature: (self, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.consumables.ammo_ctrl.StationaryReloadAmmoState", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "_"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/StationaryReloadController.py", 
    "first_line": 75, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.consumables.ammo_ctrl.StationaryReloadAmmoState.getSpecialReloadMessage

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.consumables.ammo_ctrl.StationaryReloadAmmoState", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/StationaryReloadController.py", 
    "first_line": 79, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.consumables.ammo_ctrl.StationaryReloadAmmoState.isReloadingBlocked

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.consumables.ammo_ctrl.StationaryReloadAmmoState", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/StationaryReloadController.py", 
    "first_line": 72, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.consumables.ammo_ctrl.StationaryReloadAmmoState.stationaryBaseTime

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.consumables.ammo_ctrl.StationaryReloadAmmoState"
}

### gui.battle_control.controllers.consumables.ammo_ctrl.StationaryReloadAmmoState.stationaryReloadState

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.consumables.ammo_ctrl.StationaryReloadAmmoState"
}

### gui.battle_control.controllers.consumables.ammo_ctrl.StationaryReloadAmmoState.stationaryTimeLeft

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.consumables.ammo_ctrl.StationaryReloadAmmoState"
}

### gui.battle_control.controllers.consumables.ammo_ctrl.VEHICLE_SETTING

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "ACTIVATE_EQUIPMENT", 
    "AUTOROTATION_ENABLED", 
    "CURRENT_SHELLS", 
    "NEXT_SHELLS", 
    "RELOAD_PARTIAL_CLIP", 
    "RESET_FULL_CLIP", 
    "SIEGE_MODE_ENABLED"
  ], 
  "bases": []
}

### gui.battle_control.controllers.consumables.ammo_ctrl.VehicleBuilder

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 15, 
  "attribute_names": [
    "_VehicleBuilder__assertNotSet", 
    "_VehicleBuilder__getUnpackedPostProgressionActionCDs", 
    "_VehicleBuilder__itemsFactory", 
    "_VehicleBuilder__setExtData", 
    "_VehicleBuilder__setInvData", 
    "_VehicleBuilder__updateInvData", 
    "getResult", 
    "setAmmunitionSetups", 
    "setCrew", 
    "setModifiers", 
    "setPostProgressionState", 
    "setRoleSlot", 
    "setSettings", 
    "setShells", 
    "setStrCD"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.battle_control.controllers.consumables.ammo_ctrl.VehicleBuilder._VehicleBuilder__assertNotSet

- Kind: method
- Signature: (target, keys)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.consumables.ammo_ctrl.VehicleBuilder", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "target", 
      "keys"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/gui_vehicle_builder.py", 
    "first_line": 115, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.consumables.ammo_ctrl.VehicleBuilder._VehicleBuilder__getUnpackedPostProgressionActionCDs

- Kind: method
- Signature: (self, packedCDs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.consumables.ammo_ctrl.VehicleBuilder", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "packedCDs"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/gui_vehicle_builder.py", 
    "first_line": 93, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.consumables.ammo_ctrl.VehicleBuilder._VehicleBuilder__setExtData

- Kind: method
- Signature: (self, key, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.consumables.ammo_ctrl.VehicleBuilder", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "key", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/gui_vehicle_builder.py", 
    "first_line": 105, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.consumables.ammo_ctrl.VehicleBuilder._VehicleBuilder__setInvData

- Kind: method
- Signature: (self, key, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.consumables.ammo_ctrl.VehicleBuilder", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "key", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/gui_vehicle_builder.py", 
    "first_line": 100, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.consumables.ammo_ctrl.VehicleBuilder._VehicleBuilder__updateInvData

- Kind: method
- Signature: (self, source)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.consumables.ammo_ctrl.VehicleBuilder", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "source"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/gui_vehicle_builder.py", 
    "first_line": 110, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.consumables.ammo_ctrl.VehicleBuilder.getResult

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.consumables.ammo_ctrl.VehicleBuilder", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/gui_vehicle_builder.py", 
    "first_line": 84, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.consumables.ammo_ctrl.VehicleBuilder.setAmmunitionSetups

- Kind: method
- Signature: (self, vehSetups, setupIndexes)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.consumables.ammo_ctrl.VehicleBuilder", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "vehSetups", 
      "setupIndexes"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/gui_vehicle_builder.py", 
    "first_line": 48, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.consumables.ammo_ctrl.VehicleBuilder.setCrew

- Kind: method
- Signature: (self, crewCDs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.consumables.ammo_ctrl.VehicleBuilder", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "crewCDs"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/gui_vehicle_builder.py", 
    "first_line": 29, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.consumables.ammo_ctrl.VehicleBuilder.setModifiers

- Kind: method
- Signature: (self, modifiers)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.consumables.ammo_ctrl.VehicleBuilder", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "modifiers"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/gui_vehicle_builder.py", 
    "first_line": 75, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.consumables.ammo_ctrl.VehicleBuilder.setPostProgressionState

- Kind: method
- Signature: (self, vehPostProgression, disabledSwitchGroupIDs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.consumables.ammo_ctrl.VehicleBuilder", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "vehPostProgression", 
      "disabledSwitchGroupIDs"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/gui_vehicle_builder.py", 
    "first_line": 65, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.consumables.ammo_ctrl.VehicleBuilder.setRoleSlot

- Kind: method
- Signature: (self, slotID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.consumables.ammo_ctrl.VehicleBuilder", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "slotID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/gui_vehicle_builder.py", 
    "first_line": 61, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.consumables.ammo_ctrl.VehicleBuilder.setSettings

- Kind: method
- Signature: (self, settings)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.consumables.ammo_ctrl.VehicleBuilder", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "settings"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/gui_vehicle_builder.py", 
    "first_line": 80, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.consumables.ammo_ctrl.VehicleBuilder.setShells

- Kind: method
- Signature: (self, strCD, vehSetups)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.consumables.ammo_ctrl.VehicleBuilder", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "strCD", 
      "vehSetups"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/gui_vehicle_builder.py", 
    "first_line": 34, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.consumables.ammo_ctrl.VehicleBuilder.setStrCD

- Kind: method
- Signature: (self, strCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.consumables.ammo_ctrl.VehicleBuilder", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "strCD"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/gui_vehicle_builder.py", 
    "first_line": 24, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.consumables.ammo_ctrl.VehicleMechanicKeys

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 45, 
  "attribute_names": [
    "ACCURACY_STACKS", 
    "AUTORELOADER_SURGE", 
    "AUTO_LOADER_GUN", 
    "AUTO_LOADER_GUN_BOOST", 
    "AUTO_SHOOT_GUN", 
    "AUXILIARY_ROCKET_LAUNCHER", 
    "BATTLE_FURY", 
    "BUSTLE_FEED", 
    "CHARGEABLE_BURST", 
    "CHARGE_SHOT", 
    "COMBAT_THROTTLE", 
    "CONCENTRATION_MODE", 
    "CREST_MOVING", 
    "DAMAGE_MUTABLE", 
    "DUAL_ACCURACY", 
    "DUAL_GUN", 
    "EXTRA_SHOT_CLIP", 
    "HEATING_ZONES_GUN", 
    "HYDRAULIC_CHASSIS", 
    "HYDRAULIC_WHEELED_CHASSIS", 
    "IMPROVED_RAMMING", 
    "LOW_CHARGE_SHOT", 
    "MAGAZINE_GUN", 
    "OVERHEAT_GUN", 
    "OVERHEAT_STACKS", 
    "PILLBOX_SIEGE_MODE", 
    "POWER_MODE", 
    "PROPELLANT_GUN", 
    "RECHARGEABLE_NITRO", 
    "ROCKET_ACCELERATION", 
    "SHELL_CALIBRATION", 
    "SHELL_PARAMS_SWITCHER", 
    "SIEGE_MODE", 
    "SIGHT_POINTER", 
    "STAGED_JET_BOOSTERS", 
    "STANCE_DANCE", 
    "STATIONARY_RELOAD", 
    "STUN", 
    "SUPPORT_WEAPON", 
    "TARGET_DESIGNATOR", 
    "TEMPERATURE_GUN", 
    "TRACK_WITHIN_TRACK", 
    "TURBOSHAFT_ENGINE", 
    "TWIN_GUN", 
    "WHEELED_DASH"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.battle_control.controllers.consumables.ammo_ctrl.ViewComponentsController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "_viewComponents", 
    "clearViewComponents", 
    "setViewComponents"
  ], 
  "bases": [
    "gui.battle_control.view_components.IViewComponentsController"
  ]
}

### gui.battle_control.controllers.consumables.ammo_ctrl.ViewComponentsController.clearViewComponents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.consumables.ammo_ctrl.ViewComponentsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/view_components.py", 
    "first_line": 51, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.consumables.ammo_ctrl.ViewComponentsController.setViewComponents

- Kind: method
- Signature: (self, *components)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.consumables.ammo_ctrl.ViewComponentsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/view_components.py", 
    "first_line": 48, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### gui.battle_control.controllers.consumables.ammo_ctrl._AutoReloadingBoostStateCtrl

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 20, 
  "attribute_names": [
    "_AutoReloadingBoostStateCtrl__cancelCallback", 
    "_AutoReloadingBoostStateCtrl__changeEventDispatcher", 
    "_AutoReloadingBoostStateCtrl__getCurrentBoostTimelineState", 
    "_AutoReloadingBoostStateCtrl__getNewState", 
    "_AutoReloadingBoostStateCtrl__gunSettings", 
    "_AutoReloadingBoostStateCtrl__nextStateCallbackID", 
    "_AutoReloadingBoostStateCtrl__onTimeForStateHasCome", 
    "_AutoReloadingBoostStateCtrl__prevSnapshot", 
    "_AutoReloadingBoostStateCtrl__resetWaitingToStart", 
    "_AutoReloadingBoostStateCtrl__scheduleNextState", 
    "_AutoReloadingBoostStateCtrl__serverClipTime", 
    "_AutoReloadingBoostStateCtrl__snapshot", 
    "_AutoReloadingBoostStateCtrl__state", 
    "_AutoReloadingBoostStateCtrl__stateDuration", 
    "_AutoReloadingBoostStateCtrl__stateTotalTime", 
    "_AutoReloadingBoostStateCtrl__updateState", 
    "_SHOOT_MIN_TIME_TRASHOLD", 
    "clear", 
    "destroy", 
    "setReloadingTimeSnapshot"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.battle_control.controllers.consumables.ammo_ctrl._AutoReloadingBoostStateCtrl._AutoReloadingBoostStateCtrl__cancelCallback

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.consumables.ammo_ctrl._AutoReloadingBoostStateCtrl", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/consumables/ammo_ctrl.py", 
    "first_line": 682, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.consumables.ammo_ctrl._AutoReloadingBoostStateCtrl._AutoReloadingBoostStateCtrl__getCurrentBoostTimelineState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.consumables.ammo_ctrl._AutoReloadingBoostStateCtrl", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/consumables/ammo_ctrl.py", 
    "first_line": 645, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.consumables.ammo_ctrl._AutoReloadingBoostStateCtrl._AutoReloadingBoostStateCtrl__getNewState

- Kind: method
- Signature: (self, isBoostApplicable)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.consumables.ammo_ctrl._AutoReloadingBoostStateCtrl", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "isBoostApplicable"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/consumables/ammo_ctrl.py", 
    "first_line": 619, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.consumables.ammo_ctrl._AutoReloadingBoostStateCtrl._AutoReloadingBoostStateCtrl__onTimeForStateHasCome

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.consumables.ammo_ctrl._AutoReloadingBoostStateCtrl", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/consumables/ammo_ctrl.py", 
    "first_line": 672, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.consumables.ammo_ctrl._AutoReloadingBoostStateCtrl._AutoReloadingBoostStateCtrl__resetWaitingToStart

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.consumables.ammo_ctrl._AutoReloadingBoostStateCtrl", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/consumables/ammo_ctrl.py", 
    "first_line": 669, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.consumables.ammo_ctrl._AutoReloadingBoostStateCtrl._AutoReloadingBoostStateCtrl__scheduleNextState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.consumables.ammo_ctrl._AutoReloadingBoostStateCtrl", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/consumables/ammo_ctrl.py", 
    "first_line": 677, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.consumables.ammo_ctrl._AutoReloadingBoostStateCtrl._AutoReloadingBoostStateCtrl__updateState

- Kind: method
- Signature: (self, state, stateDuration, stateTotalTime, extraData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.consumables.ammo_ctrl._AutoReloadingBoostStateCtrl", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "state", 
      "stateDuration", 
      "stateTotalTime", 
      "extraData"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/consumables/ammo_ctrl.py", 
    "first_line": 687, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.consumables.ammo_ctrl._AutoReloadingBoostStateCtrl.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.consumables.ammo_ctrl._AutoReloadingBoostStateCtrl", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/consumables/ammo_ctrl.py", 
    "first_line": 594, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.consumables.ammo_ctrl._AutoReloadingBoostStateCtrl.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.consumables.ammo_ctrl._AutoReloadingBoostStateCtrl", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/consumables/ammo_ctrl.py", 
    "first_line": 599, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.consumables.ammo_ctrl._AutoReloadingBoostStateCtrl.setReloadingTimeSnapshot

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.consumables.ammo_ctrl._AutoReloadingBoostStateCtrl", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "snapshot", 
      "isBoostApplicable", 
      "gunSettings", 
      "clipTime"
    ], 
    "code_flags": 24643, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/battle_control/controllers/consumables/ammo_ctrl.py", 
    "first_line": 606, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.consumables.ammo_ctrl._AutoShootsCtrl

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "_AutoShootsCtrl__callbackID", 
    "_AutoShootsCtrl__clearCallback", 
    "_AutoShootsCtrl__isStarted", 
    "_AutoShootsCtrl__proxy", 
    "_AutoShootsCtrl__setCallback", 
    "_AutoShootsCtrl__update", 
    "destroy", 
    "process", 
    "reset"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.battle_control.controllers.consumables.ammo_ctrl._AutoShootsCtrl._AutoShootsCtrl__clearCallback

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.consumables.ammo_ctrl._AutoShootsCtrl", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/consumables/ammo_ctrl.py", 
    "first_line": 560, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.consumables.ammo_ctrl._AutoShootsCtrl._AutoShootsCtrl__setCallback

- Kind: method
- Signature: (self, reloadTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.consumables.ammo_ctrl._AutoShootsCtrl", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "reloadTime"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/consumables/ammo_ctrl.py", 
    "first_line": 555, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.consumables.ammo_ctrl._AutoShootsCtrl._AutoShootsCtrl__update

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.consumables.ammo_ctrl._AutoShootsCtrl", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/consumables/ammo_ctrl.py", 
    "first_line": 565, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.consumables.ammo_ctrl._AutoShootsCtrl.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.consumables.ammo_ctrl._AutoShootsCtrl", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/consumables/ammo_ctrl.py", 
    "first_line": 522, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.consumables.ammo_ctrl._AutoShootsCtrl.process

- Kind: method
- Signature: (self, timeLeft, prevTimeLeft)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.consumables.ammo_ctrl._AutoShootsCtrl", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "timeLeft", 
      "prevTimeLeft"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/consumables/ammo_ctrl.py", 
    "first_line": 530, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.consumables.ammo_ctrl._AutoShootsCtrl.reset

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.consumables.ammo_ctrl._AutoShootsCtrl", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/consumables/ammo_ctrl.py", 
    "first_line": 526, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.consumables.ammo_ctrl._BurstSettings

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

_BurstSettings(size, interval, syncReloading)

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "interval", 
    "size", 
    "syncReloading"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

### gui.battle_control.controllers.consumables.ammo_ctrl._BurstSettings._asdict

- Kind: method
- Signature: (t)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.consumables.ammo_ctrl._BurstSettings", 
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

### gui.battle_control.controllers.consumables.ammo_ctrl._BurstSettings._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new _BurstSettings object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.consumables.ammo_ctrl._BurstSettings", 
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

### gui.battle_control.controllers.consumables.ammo_ctrl._BurstSettings._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new _BurstSettings object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.consumables.ammo_ctrl._BurstSettings", 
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

### gui.battle_control.controllers.consumables.ammo_ctrl._BurstSettings.interval

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 1

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.consumables.ammo_ctrl._BurstSettings"
}

### gui.battle_control.controllers.consumables.ammo_ctrl._BurstSettings.size

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 0

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.consumables.ammo_ctrl._BurstSettings"
}

### gui.battle_control.controllers.consumables.ammo_ctrl._BurstSettings.syncReloading

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 2

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.consumables.ammo_ctrl._BurstSettings"
}

### gui.battle_control.controllers.consumables.ammo_ctrl._ClipSettings

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

_ClipSettings(size, interval)

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "interval", 
    "size"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

### gui.battle_control.controllers.consumables.ammo_ctrl._ClipSettings._asdict

- Kind: method
- Signature: (t)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.consumables.ammo_ctrl._ClipSettings", 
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

### gui.battle_control.controllers.consumables.ammo_ctrl._ClipSettings._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new _ClipSettings object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.consumables.ammo_ctrl._ClipSettings", 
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

### gui.battle_control.controllers.consumables.ammo_ctrl._ClipSettings._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new _ClipSettings object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.consumables.ammo_ctrl._ClipSettings", 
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

### gui.battle_control.controllers.consumables.ammo_ctrl._ClipSettings.interval

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 1

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.consumables.ammo_ctrl._ClipSettings"
}

### gui.battle_control.controllers.consumables.ammo_ctrl._ClipSettings.size

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 0

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.consumables.ammo_ctrl._ClipSettings"
}

### gui.battle_control.controllers.consumables.ammo_ctrl._DEFAULT_GUN_SETTINGS

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
  "attribute_names": [
    {
      "name": "reloadEffect", 
      "type": "__builtin__.NoneType"
    }, 
    {
      "name": "autoReload", 
      "type": "__builtin__.NoneType"
    }, 
    {
      "name": "mechanicsParams", 
      "type": "__builtin__.dict"
    }, 
    {
      "name": "clip", 
      "type": "gui.battle_control.controllers.consumables.ammo_ctrl._ClipSettings"
    }, 
    {
      "name": "vehicleID", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "tags", 
      "type": "__builtin__.frozenset"
    }, 
    {
      "name": "extraReloadTime", 
      "type": "__builtin__.float"
    }, 
    {
      "name": "shellChangeFactor", 
      "type": "__builtin__.float"
    }, 
    {
      "name": "burst", 
      "type": "gui.battle_control.controllers.consumables.ammo_ctrl._BurstSettings"
    }, 
    {
      "name": "_GunSettings__crewBoundTotalFactor", 
      "type": "__builtin__.NoneType"
    }, 
    {
      "name": "shots", 
      "type": "__builtin__.dict"
    }, 
    {
      "name": "twinGunFactor", 
      "type": "__builtin__.float"
    }, 
    {
      "name": "autoShoot", 
      "type": "__builtin__.NoneType"
    }
  ], 
  "class": "gui.battle_control.controllers.consumables.ammo_ctrl._GunSettings"
}

### gui.battle_control.controllers.consumables.ammo_ctrl._DUPLET_SHELLS_AMOUNT

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### gui.battle_control.controllers.consumables.ammo_ctrl._DualGunShellChangeTime

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

_DualGunShellChangeTime(left, right, activeIdx)

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "activeIdx", 
    "left", 
    "right"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

### gui.battle_control.controllers.consumables.ammo_ctrl._DualGunShellChangeTime._asdict

- Kind: method
- Signature: (t)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.consumables.ammo_ctrl._DualGunShellChangeTime", 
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

### gui.battle_control.controllers.consumables.ammo_ctrl._DualGunShellChangeTime._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new _DualGunShellChangeTime object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.consumables.ammo_ctrl._DualGunShellChangeTime", 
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

### gui.battle_control.controllers.consumables.ammo_ctrl._DualGunShellChangeTime._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new _DualGunShellChangeTime object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.consumables.ammo_ctrl._DualGunShellChangeTime", 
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

### gui.battle_control.controllers.consumables.ammo_ctrl._DualGunShellChangeTime.activeIdx

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 2

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.consumables.ammo_ctrl._DualGunShellChangeTime"
}

### gui.battle_control.controllers.consumables.ammo_ctrl._DualGunShellChangeTime.left

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 0

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.consumables.ammo_ctrl._DualGunShellChangeTime"
}

### gui.battle_control.controllers.consumables.ammo_ctrl._DualGunShellChangeTime.right

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 1

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.consumables.ammo_ctrl._DualGunShellChangeTime"
}

### gui.battle_control.controllers.consumables.ammo_ctrl._GunSettings

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 27, 
  "attribute_names": [
    "fromVehicle", 
    "getClipInterval", 
    "getCrewBoundTotalFactor", 
    "getLastAmmoCount", 
    "getPiercingPower", 
    "getShellChangeFactor", 
    "getShellDescriptor", 
    "getShotIndex", 
    "getShotSpeed", 
    "getTwinGunFactor", 
    "hasAutoBoost", 
    "hasAutoReload", 
    "hasAutoShoot", 
    "hasExtraShot", 
    "hasShellChangeFactor", 
    "isBurstAndClip", 
    "isCassetteClip", 
    "isControllableReload", 
    "isDualGun", 
    "isMagazineClip", 
    "isOnlyBurst", 
    "isRegularClip", 
    "isShellCalibration", 
    "isTwinGun", 
    "isUnlimitedClip", 
    "lowCurrentAmmo", 
    "temperatureParams"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.battle_control.controllers.consumables.ammo_ctrl._GunSettings.fromVehicle

- Kind: method
- Signature: (cls, vehicleID, vehicleDescr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.consumables.ammo_ctrl._GunSettings", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "vehicleID", 
      "vehicleDescr"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/consumables/ammo_ctrl.py", 
    "first_line": 105, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.consumables.ammo_ctrl._GunSettings.getClipInterval

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.consumables.ammo_ctrl._GunSettings", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/consumables/ammo_ctrl.py", 
    "first_line": 214, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.consumables.ammo_ctrl._GunSettings.getCrewBoundTotalFactor

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.consumables.ammo_ctrl._GunSettings", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/consumables/ammo_ctrl.py", 
    "first_line": 217, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.consumables.ammo_ctrl._GunSettings.getLastAmmoCount

- Kind: method
- Signature: (self, shellsAmount)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.consumables.ammo_ctrl._GunSettings", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "shellsAmount"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/consumables/ammo_ctrl.py", 
    "first_line": 238, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.consumables.ammo_ctrl._GunSettings.getPiercingPower

- Kind: method
- Signature: (self, intCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.consumables.ammo_ctrl._GunSettings", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "intCD"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/consumables/ammo_ctrl.py", 
    "first_line": 243, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.consumables.ammo_ctrl._GunSettings.getShellChangeFactor

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.consumables.ammo_ctrl._GunSettings", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/consumables/ammo_ctrl.py", 
    "first_line": 251, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.consumables.ammo_ctrl._GunSettings.getShellDescriptor

- Kind: method
- Signature: (self, intCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.consumables.ammo_ctrl._GunSettings", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "intCD"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/consumables/ammo_ctrl.py", 
    "first_line": 254, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.consumables.ammo_ctrl._GunSettings.getShotIndex

- Kind: method
- Signature: (self, intCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.consumables.ammo_ctrl._GunSettings", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "intCD"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/consumables/ammo_ctrl.py", 
    "first_line": 262, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.consumables.ammo_ctrl._GunSettings.getShotSpeed

- Kind: method
- Signature: (self, intCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.consumables.ammo_ctrl._GunSettings", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "intCD"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/consumables/ammo_ctrl.py", 
    "first_line": 270, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.consumables.ammo_ctrl._GunSettings.getTwinGunFactor

- Kind: method
- Signature: (self, currShellsAmount, nextShellsAmount)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.consumables.ammo_ctrl._GunSettings", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "currShellsAmount", 
      "nextShellsAmount"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/consumables/ammo_ctrl.py", 
    "first_line": 278, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.consumables.ammo_ctrl._GunSettings.hasAutoBoost

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.consumables.ammo_ctrl._GunSettings", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/consumables/ammo_ctrl.py", 
    "first_line": 199, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.consumables.ammo_ctrl._GunSettings.hasAutoReload

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.consumables.ammo_ctrl._GunSettings", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/consumables/ammo_ctrl.py", 
    "first_line": 196, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.consumables.ammo_ctrl._GunSettings.hasAutoShoot

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.consumables.ammo_ctrl._GunSettings", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/consumables/ammo_ctrl.py", 
    "first_line": 193, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.consumables.ammo_ctrl._GunSettings.hasExtraShot

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.consumables.ammo_ctrl._GunSettings", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/consumables/ammo_ctrl.py", 
    "first_line": 211, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.consumables.ammo_ctrl._GunSettings.hasShellChangeFactor

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.consumables.ammo_ctrl._GunSettings", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/consumables/ammo_ctrl.py", 
    "first_line": 208, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.consumables.ammo_ctrl._HUNDRED_PERCENT

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.float"
}

### gui.battle_control.controllers.consumables.ammo_ctrl._IGNORED_RELOADING_TIME

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.float"
}

### gui.battle_control.controllers.consumables.ammo_ctrl._TIME_CORRECTION_THRESHOLD

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.float"
}

### gui.battle_control.controllers.consumables.ammo_ctrl._logger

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

### gui.battle_control.controllers.consumables.ammo_ctrl.aggregateKpi

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "kpiList", 
      "aggregated"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/gui/shared/items_parameters/functions.py", 
    "first_line": 97, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.consumables.ammo_ctrl.cached_property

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

### gui.battle_control.controllers.consumables.ammo_ctrl.ceil

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

ceil(x)

Return the ceiling of x as a float.
This is the smallest integral value >= x.

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "callable_type": "__builtin__.builtin_function_or_method", 
    "doc_signature": "ceil(x)\n\nReturn the ceiling of x as a float.\nThis is the smallest integral value >= x.", 
    "kind": "native_callable"
  }
}

### gui.battle_control.controllers.consumables.ammo_ctrl.defaultdict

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

### gui.battle_control.controllers.consumables.ammo_ctrl.fabs

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

fabs(x)

Return the absolute value of the float x.

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "callable_type": "__builtin__.builtin_function_or_method", 
    "doc_signature": "fabs(x)\n\nReturn the absolute value of the float x.", 
    "kind": "native_callable"
  }
}

### gui.battle_control.controllers.consumables.ammo_ctrl.first

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "sequence", 
      "default"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client_common/shared_utils/__init__.py", 
    "first_line": 109, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.consumables.ammo_ctrl.getExtraReloadTime

- Kind: function
- Signature: (vehicleDescr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "vehicleDescr"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/items/utils.py", 
    "first_line": 244, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.consumables.ammo_ctrl.getMechanicFromMechanicsParams

- Kind: function
- Signature: (mechanicParams, mechanicKey)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "mechanicParams", 
      "mechanicKey"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/vehicles/mechanics/mechanic_helpers.py", 
    "first_line": 91, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.consumables.ammo_ctrl.isMechanicInMechanicsParams

- Kind: function
- Signature: (mechanicParams, mechanicKey)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "mechanicParams", 
      "mechanicKey"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/vehicles/mechanics/mechanic_helpers.py", 
    "first_line": 86, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.consumables.ammo_ctrl.kpiFromCrewSkills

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
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/items_parameters/functions.py", 
    "first_line": 147, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.consumables.ammo_ctrl.namedtuple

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

### gui.battle_control.controllers.consumables.ammo_ctrl.round_py2_style_int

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
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/math_common.py", 
    "first_line": 53, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.consumables.ammo_ctrl.viewitems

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
    "first_line": 272, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

### gui.battle_control.controllers.consumables.ammo_ctrl.viewvalues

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

- gui.battle_control.controllers.consumables.ammo_ctrl.AUTOLOADERBOOSTVIEWSTATES — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.battle_control.controllers.consumables.ammo_ctrl.AmmoController — DECLARES_METHOD → gui.battle_control.controllers.consumables.ammo_ctrl.AmmoController._AmmoController__canChangeShell (Runtime class dictionary)
- gui.battle_control.controllers.consumables.ammo_ctrl.AmmoController — DECLARES_METHOD → gui.battle_control.controllers.consumables.ammo_ctrl.AmmoController._AmmoController__collectAmmoStates (Runtime class dictionary)
- gui.battle_control.controllers.consumables.ammo_ctrl.AmmoController — DECLARES_METHOD → gui.battle_control.controllers.consumables.ammo_ctrl.AmmoController._AmmoController__computePredictedReloadingTime (Runtime class dictionary)
- gui.battle_control.controllers.consumables.ammo_ctrl.AmmoController — DECLARES_METHOD → gui.battle_control.controllers.consumables.ammo_ctrl.AmmoController._AmmoController__getFirstAvailableShell (Runtime class dictionary)
- gui.battle_control.controllers.consumables.ammo_ctrl.AmmoController — DECLARES_METHOD → gui.battle_control.controllers.consumables.ammo_ctrl.AmmoController._AmmoController__getPredictedLoadShells (Runtime class dictionary)
- gui.battle_control.controllers.consumables.ammo_ctrl.AmmoController — DECLARES_METHOD → gui.battle_control.controllers.consumables.ammo_ctrl.AmmoController._AmmoController__getPredictedNextShells (Runtime class dictionary)
- gui.battle_control.controllers.consumables.ammo_ctrl.AmmoController — DECLARES_METHOD → gui.battle_control.controllers.consumables.ammo_ctrl.AmmoController._AmmoController__getPredictedPartiallyReloadingTime (Runtime class dictionary)
- gui.battle_control.controllers.consumables.ammo_ctrl.AmmoController — DECLARES_METHOD → gui.battle_control.controllers.consumables.ammo_ctrl.AmmoController._AmmoController__isBattlePeriod (Runtime class dictionary)
- gui.battle_control.controllers.consumables.ammo_ctrl.AmmoController — DECLARES_METHOD → gui.battle_control.controllers.consumables.ammo_ctrl.AmmoController._AmmoController__isClipResetAvailable (Runtime class dictionary)
- gui.battle_control.controllers.consumables.ammo_ctrl.AmmoController — DECLARES_METHOD → gui.battle_control.controllers.consumables.ammo_ctrl.AmmoController._AmmoController__isInfiniteShell (Runtime class dictionary)
- gui.battle_control.controllers.consumables.ammo_ctrl.AmmoController — DECLARES_METHOD → gui.battle_control.controllers.consumables.ammo_ctrl.AmmoController._AmmoController__notifyAboutAutoReloadTimeChanges (Runtime class dictionary)
- gui.battle_control.controllers.consumables.ammo_ctrl.AmmoController — DECLARES_METHOD → gui.battle_control.controllers.consumables.ammo_ctrl.AmmoController._AmmoController__onCurrentShellChanged (Runtime class dictionary)
- gui.battle_control.controllers.consumables.ammo_ctrl.AmmoController — DECLARES_METHOD → gui.battle_control.controllers.consumables.ammo_ctrl.AmmoController._AmmoController__onNextShellChanged (Runtime class dictionary)
- gui.battle_control.controllers.consumables.ammo_ctrl.AmmoController — DECLARES_METHOD → gui.battle_control.controllers.consumables.ammo_ctrl.AmmoController._AmmoController__shotFail (Runtime class dictionary)
- gui.battle_control.controllers.consumables.ammo_ctrl.AmmoController — DECLARES_METHOD → gui.battle_control.controllers.consumables.ammo_ctrl.AmmoController._AmmoController__updateAmmoStates (Runtime class dictionary)
- gui.battle_control.controllers.consumables.ammo_ctrl.AmmoController — DECLARES_METHOD → gui.battle_control.controllers.consumables.ammo_ctrl.AmmoController._AmmoController__updatePartiallyReloadingState (Runtime class dictionary)
- gui.battle_control.controllers.consumables.ammo_ctrl.AmmoController — DECLARES_METHOD → gui.battle_control.controllers.consumables.ammo_ctrl.AmmoController._AmmoController__updateStationaryReloadingState (Runtime class dictionary)
- gui.battle_control.controllers.consumables.ammo_ctrl.AmmoController — DECLARES_METHOD → gui.battle_control.controllers.consumables.ammo_ctrl.AmmoController.canQuickShellChange (Runtime class dictionary)
- gui.battle_control.controllers.consumables.ammo_ctrl.AmmoController — DECLARES_METHOD → gui.battle_control.controllers.consumables.ammo_ctrl.AmmoController.canShoot (Runtime class dictionary)
- gui.battle_control.controllers.consumables.ammo_ctrl.AmmoController — DECLARES_METHOD → gui.battle_control.controllers.consumables.ammo_ctrl.AmmoController.changeSetting (Runtime class dictionary)
- gui.battle_control.controllers.consumables.ammo_ctrl.AmmoController — DECLARES_METHOD → gui.battle_control.controllers.consumables.ammo_ctrl.AmmoController.clear (Runtime class dictionary)
- gui.battle_control.controllers.consumables.ammo_ctrl.AmmoController — DECLARES_METHOD → gui.battle_control.controllers.consumables.ammo_ctrl.AmmoController.clearAmmo (Runtime class dictionary)
- gui.battle_control.controllers.consumables.ammo_ctrl.AmmoController — DECLARES_METHOD → gui.battle_control.controllers.consumables.ammo_ctrl.AmmoController.getAllShellsQuantityLeft (Runtime class dictionary)
- gui.battle_control.controllers.consumables.ammo_ctrl.AmmoController — DECLARES_METHOD → gui.battle_control.controllers.consumables.ammo_ctrl.AmmoController.getClipPercentLeft (Runtime class dictionary)
- gui.battle_control.controllers.consumables.ammo_ctrl.AmmoController — DECLARES_METHOD → gui.battle_control.controllers.consumables.ammo_ctrl.AmmoController.getControllerID (Runtime class dictionary)
- gui.battle_control.controllers.consumables.ammo_ctrl.AmmoController — DECLARES_METHOD → gui.battle_control.controllers.consumables.ammo_ctrl.AmmoController.getCurrentShellCD (Runtime class dictionary)
- gui.battle_control.controllers.consumables.ammo_ctrl.AmmoController — DECLARES_METHOD → gui.battle_control.controllers.consumables.ammo_ctrl.AmmoController.getCurrentShells (Runtime class dictionary)
- gui.battle_control.controllers.consumables.ammo_ctrl.AmmoController — DECLARES_METHOD → gui.battle_control.controllers.consumables.ammo_ctrl.AmmoController.getDualGunShellChangeTime (Runtime class dictionary)
- gui.battle_control.controllers.consumables.ammo_ctrl.AmmoController — DECLARES_METHOD → gui.battle_control.controllers.consumables.ammo_ctrl.AmmoController.getGunReloadingState (Runtime class dictionary)
- gui.battle_control.controllers.consumables.ammo_ctrl.AmmoController — DECLARES_METHOD → gui.battle_control.controllers.consumables.ammo_ctrl.AmmoController.getGunSettings (Runtime class dictionary)
- gui.battle_control.controllers.consumables.ammo_ctrl.AmmoController — DECLARES_METHOD → gui.battle_control.controllers.consumables.ammo_ctrl.AmmoController.getIntuitionReloadInProcess (Runtime class dictionary)
- gui.battle_control.controllers.consumables.ammo_ctrl.AmmoController — DECLARES_METHOD → gui.battle_control.controllers.consumables.ammo_ctrl.AmmoController.getNextSettingCode (Runtime class dictionary)
- gui.battle_control.controllers.consumables.ammo_ctrl.AmmoController — DECLARES_METHOD → gui.battle_control.controllers.consumables.ammo_ctrl.AmmoController.getNextShellCD (Runtime class dictionary)
- gui.battle_control.controllers.consumables.ammo_ctrl.AmmoController — DECLARES_METHOD → gui.battle_control.controllers.consumables.ammo_ctrl.AmmoController.getOrderedShellsLayout (Runtime class dictionary)
- gui.battle_control.controllers.consumables.ammo_ctrl.AmmoController — DECLARES_METHOD → gui.battle_control.controllers.consumables.ammo_ctrl.AmmoController.getPartiallyReloadingClipState (Runtime class dictionary)
- gui.battle_control.controllers.consumables.ammo_ctrl.AmmoController — DECLARES_METHOD → gui.battle_control.controllers.consumables.ammo_ctrl.AmmoController.getPredictedState (Runtime class dictionary)
- gui.battle_control.controllers.consumables.ammo_ctrl.AmmoController — DECLARES_METHOD → gui.battle_control.controllers.consumables.ammo_ctrl.AmmoController.getQuickShellChangeTimes (Runtime class dictionary)
- gui.battle_control.controllers.consumables.ammo_ctrl.AmmoController — DECLARES_METHOD → gui.battle_control.controllers.consumables.ammo_ctrl.AmmoController.getRelloadEffect (Runtime class dictionary)
- gui.battle_control.controllers.consumables.ammo_ctrl.AmmoController — DECLARES_METHOD → gui.battle_control.controllers.consumables.ammo_ctrl.AmmoController.getShellChangeTime (Runtime class dictionary)
- gui.battle_control.controllers.consumables.ammo_ctrl.AmmoController — DECLARES_METHOD → gui.battle_control.controllers.consumables.ammo_ctrl.AmmoController.getShells (Runtime class dictionary)
- gui.battle_control.controllers.consumables.ammo_ctrl.AmmoController — DECLARES_METHOD → gui.battle_control.controllers.consumables.ammo_ctrl.AmmoController.getShellsLayout (Runtime class dictionary)
- gui.battle_control.controllers.consumables.ammo_ctrl.AmmoController — DECLARES_METHOD → gui.battle_control.controllers.consumables.ammo_ctrl.AmmoController.getShellsOrderIter (Runtime class dictionary)
- gui.battle_control.controllers.consumables.ammo_ctrl.AmmoController — DECLARES_METHOD → gui.battle_control.controllers.consumables.ammo_ctrl.AmmoController.getShellsQuantityLeft (Runtime class dictionary)
- gui.battle_control.controllers.consumables.ammo_ctrl.AmmoController — DECLARES_METHOD → gui.battle_control.controllers.consumables.ammo_ctrl.AmmoController.getSpecialReloadMessage (Runtime class dictionary)
- gui.battle_control.controllers.consumables.ammo_ctrl.AmmoController — DECLARES_METHOD → gui.battle_control.controllers.consumables.ammo_ctrl.AmmoController.getStationaryReloadState (Runtime class dictionary)
- gui.battle_control.controllers.consumables.ammo_ctrl.AmmoController — DECLARES_METHOD → gui.battle_control.controllers.consumables.ammo_ctrl.AmmoController.handleAmmoChoice (Runtime class dictionary)
- gui.battle_control.controllers.consumables.ammo_ctrl.AmmoController — DECLARES_METHOD → gui.battle_control.controllers.consumables.ammo_ctrl.AmmoController.hasPreselectedShell (Runtime class dictionary)
- gui.battle_control.controllers.consumables.ammo_ctrl.AmmoController — DECLARES_METHOD → gui.battle_control.controllers.consumables.ammo_ctrl.AmmoController.isGunReloading (Runtime class dictionary)
- gui.battle_control.controllers.consumables.ammo_ctrl.AmmoController — DECLARES_METHOD → gui.battle_control.controllers.consumables.ammo_ctrl.AmmoController.isShootPossible (Runtime class dictionary)
- gui.battle_control.controllers.consumables.ammo_ctrl.AmmoController — DECLARES_METHOD → gui.battle_control.controllers.consumables.ammo_ctrl.AmmoController.postBattle (Runtime class dictionary)
- gui.battle_control.controllers.consumables.ammo_ctrl.AmmoController — DECLARES_METHOD → gui.battle_control.controllers.consumables.ammo_ctrl.AmmoController.preprocessGunReloadTime (Runtime class dictionary)
- gui.battle_control.controllers.consumables.ammo_ctrl.AmmoController — DECLARES_METHOD → gui.battle_control.controllers.consumables.ammo_ctrl.AmmoController.preprocessStationaryGunReloadTime (Runtime class dictionary)
- gui.battle_control.controllers.consumables.ammo_ctrl.AmmoController — DECLARES_METHOD → gui.battle_control.controllers.consumables.ammo_ctrl.AmmoController.refreshGunReloading (Runtime class dictionary)
- gui.battle_control.controllers.consumables.ammo_ctrl.AmmoController — DECLARES_METHOD → gui.battle_control.controllers.consumables.ammo_ctrl.AmmoController.reloadClip (Runtime class dictionary)
- gui.battle_control.controllers.consumables.ammo_ctrl.AmmoController — DECLARES_METHOD → gui.battle_control.controllers.consumables.ammo_ctrl.AmmoController.resetShellsSettings (Runtime class dictionary)
- gui.battle_control.controllers.consumables.ammo_ctrl.AmmoController — DECLARES_METHOD → gui.battle_control.controllers.consumables.ammo_ctrl.AmmoController.setClipReloadTime (Runtime class dictionary)
- gui.battle_control.controllers.consumables.ammo_ctrl.AmmoController — DECLARES_METHOD → gui.battle_control.controllers.consumables.ammo_ctrl.AmmoController.setCurrentShellCD (Runtime class dictionary)
- gui.battle_control.controllers.consumables.ammo_ctrl.AmmoController — DECLARES_METHOD → gui.battle_control.controllers.consumables.ammo_ctrl.AmmoController.setDualGunQuickChangeReady (Runtime class dictionary)
- gui.battle_control.controllers.consumables.ammo_ctrl.AmmoController — DECLARES_METHOD → gui.battle_control.controllers.consumables.ammo_ctrl.AmmoController.setDualGunShellChangeTime (Runtime class dictionary)
- gui.battle_control.controllers.consumables.ammo_ctrl.AmmoController — DECLARES_METHOD → gui.battle_control.controllers.consumables.ammo_ctrl.AmmoController.setGunReloadTime (Runtime class dictionary)
- gui.battle_control.controllers.consumables.ammo_ctrl.AmmoController — DECLARES_METHOD → gui.battle_control.controllers.consumables.ammo_ctrl.AmmoController.setGunSettings (Runtime class dictionary)
- gui.battle_control.controllers.consumables.ammo_ctrl.AmmoController — DECLARES_METHOD → gui.battle_control.controllers.consumables.ammo_ctrl.AmmoController.setNextShellCD (Runtime class dictionary)
- gui.battle_control.controllers.consumables.ammo_ctrl.AmmoController — DECLARES_METHOD → gui.battle_control.controllers.consumables.ammo_ctrl.AmmoController.setQuickChangerFactor (Runtime class dictionary)
- gui.battle_control.controllers.consumables.ammo_ctrl.AmmoController — DECLARES_METHOD → gui.battle_control.controllers.consumables.ammo_ctrl.AmmoController.setServerGunReloadTime (Runtime class dictionary)
- gui.battle_control.controllers.consumables.ammo_ctrl.AmmoController — DECLARES_METHOD → gui.battle_control.controllers.consumables.ammo_ctrl.AmmoController.setShells (Runtime class dictionary)
- gui.battle_control.controllers.consumables.ammo_ctrl.AmmoController — DECLARES_METHOD → gui.battle_control.controllers.consumables.ammo_ctrl.AmmoController.setViewComponents (Runtime class dictionary)
- gui.battle_control.controllers.consumables.ammo_ctrl.AmmoController — DECLARES_METHOD → gui.battle_control.controllers.consumables.ammo_ctrl.AmmoController.shellInAmmo (Runtime class dictionary)
- gui.battle_control.controllers.consumables.ammo_ctrl.AmmoController — DECLARES_METHOD → gui.battle_control.controllers.consumables.ammo_ctrl.AmmoController.startControl (Runtime class dictionary)
- gui.battle_control.controllers.consumables.ammo_ctrl.AmmoController — DECLARES_METHOD → gui.battle_control.controllers.consumables.ammo_ctrl.AmmoController.stopControl (Runtime class dictionary)
- gui.battle_control.controllers.consumables.ammo_ctrl.AmmoController — DECLARES_METHOD → gui.battle_control.controllers.consumables.ammo_ctrl.AmmoController.triggerReloadEffect (Runtime class dictionary)
- gui.battle_control.controllers.consumables.ammo_ctrl.AmmoController — DECLARES_METHOD → gui.battle_control.controllers.consumables.ammo_ctrl.AmmoController.updateAmmoStates (Runtime class dictionary)
- gui.battle_control.controllers.consumables.ammo_ctrl.AmmoController — DECLARES_METHOD → gui.battle_control.controllers.consumables.ammo_ctrl.AmmoController.updateForNewSetup (Runtime class dictionary)
- gui.battle_control.controllers.consumables.ammo_ctrl.AmmoController — DECLARES_METHOD → gui.battle_control.controllers.consumables.ammo_ctrl.AmmoController.updateShellChangeTime (Runtime class dictionary)
- gui.battle_control.controllers.consumables.ammo_ctrl.AmmoController — DECLARES_METHOD → gui.battle_control.controllers.consumables.ammo_ctrl.AmmoController.updateVehicleQuickShellChanger (Runtime class dictionary)
- gui.battle_control.controllers.consumables.ammo_ctrl.AmmoController — DECLARES_PROPERTY → gui.battle_control.controllers.consumables.ammo_ctrl.AmmoController.ammoStatesInfo (Runtime property descriptor)
- gui.battle_control.controllers.consumables.ammo_ctrl.AmmoController — INHERITS → gui.battle_control.view_components.ViewComponentsController (Runtime class __bases__)
- gui.battle_control.controllers.consumables.ammo_ctrl.AmmoController — INHERITS → gui.shared.utils.MethodsRules.MethodsRules (Runtime class __bases__)
- gui.battle_control.controllers.consumables.ammo_ctrl.AmmoReplayPlayer — DECLARES_METHOD → gui.battle_control.controllers.consumables.ammo_ctrl.AmmoReplayPlayer._AmmoReplayPlayer__onAmmoSettingChanged (Runtime class dictionary)
- gui.battle_control.controllers.consumables.ammo_ctrl.AmmoReplayPlayer — DECLARES_METHOD → gui.battle_control.controllers.consumables.ammo_ctrl.AmmoReplayPlayer.changeSetting (Runtime class dictionary)
- gui.battle_control.controllers.consumables.ammo_ctrl.AmmoReplayPlayer — DECLARES_METHOD → gui.battle_control.controllers.consumables.ammo_ctrl.AmmoReplayPlayer.clear (Runtime class dictionary)
- gui.battle_control.controllers.consumables.ammo_ctrl.AmmoReplayPlayer — INHERITS → gui.battle_control.controllers.consumables.ammo_ctrl.AmmoController (Runtime class __bases__)
- gui.battle_control.controllers.consumables.ammo_ctrl.AmmoReplayRecorder — DECLARES_METHOD → gui.battle_control.controllers.consumables.ammo_ctrl.AmmoReplayRecorder.changeSetting (Runtime class dictionary)
- gui.battle_control.controllers.consumables.ammo_ctrl.AmmoReplayRecorder — DECLARES_METHOD → gui.battle_control.controllers.consumables.ammo_ctrl.AmmoReplayRecorder.clear (Runtime class dictionary)
- gui.battle_control.controllers.consumables.ammo_ctrl.AmmoReplayRecorder — DECLARES_METHOD → gui.battle_control.controllers.consumables.ammo_ctrl.AmmoReplayRecorder.setGunReloadTime (Runtime class dictionary)
- gui.battle_control.controllers.consumables.ammo_ctrl.AmmoReplayRecorder — INHERITS → gui.battle_control.controllers.consumables.ammo_ctrl.AmmoController (Runtime class __bases__)
- gui.battle_control.controllers.consumables.ammo_ctrl.AmmoShootPossibility — INHERITS → enum.IntEnum (Runtime class __bases__)
- gui.battle_control.controllers.consumables.ammo_ctrl.AmmoStatesROCollection — DECLARES_METHOD → gui.battle_control.controllers.consumables.ammo_ctrl.AmmoStatesROCollection.canChangeVehicleSetting (Runtime class dictionary)
- gui.battle_control.controllers.consumables.ammo_ctrl.AmmoStatesROCollection — DECLARES_METHOD → gui.battle_control.controllers.consumables.ammo_ctrl.AmmoStatesROCollection.canShootValidation (Runtime class dictionary)
- gui.battle_control.controllers.consumables.ammo_ctrl.AmmoStatesROCollection — DECLARES_METHOD → gui.battle_control.controllers.consumables.ammo_ctrl.AmmoStatesROCollection.getAmmoMode (Runtime class dictionary)
- gui.battle_control.controllers.consumables.ammo_ctrl.AmmoStatesROCollection — DECLARES_METHOD → gui.battle_control.controllers.consumables.ammo_ctrl.AmmoStatesROCollection.getShellReloadTimes (Runtime class dictionary)
- gui.battle_control.controllers.consumables.ammo_ctrl.AmmoStatesROCollection — DECLARES_METHOD → gui.battle_control.controllers.consumables.ammo_ctrl.AmmoStatesROCollection.getShootPossibility (Runtime class dictionary)
- gui.battle_control.controllers.consumables.ammo_ctrl.AmmoStatesROCollection — DECLARES_METHOD → gui.battle_control.controllers.consumables.ammo_ctrl.AmmoStatesROCollection.getShotsAmount (Runtime class dictionary)
- gui.battle_control.controllers.consumables.ammo_ctrl.AmmoStatesROCollection — DECLARES_METHOD → gui.battle_control.controllers.consumables.ammo_ctrl.AmmoStatesROCollection.getSpecialReloadMessage (Runtime class dictionary)
- gui.battle_control.controllers.consumables.ammo_ctrl.AmmoStatesROCollection — DECLARES_METHOD → gui.battle_control.controllers.consumables.ammo_ctrl.AmmoStatesROCollection.isReloadingBlocked (Runtime class dictionary)
- gui.battle_control.controllers.consumables.ammo_ctrl.AmmoStatesROCollection — DECLARES_PROPERTY → gui.battle_control.controllers.consumables.ammo_ctrl.AmmoStatesROCollection.ammoStates (Runtime property descriptor)
- gui.battle_control.controllers.consumables.ammo_ctrl.AmmoStatesROCollection — DECLARES_PROPERTY → gui.battle_control.controllers.consumables.ammo_ctrl.AmmoStatesROCollection.chargeableBurstAmmoState (Runtime property descriptor)
- gui.battle_control.controllers.consumables.ammo_ctrl.AmmoStatesROCollection — DECLARES_PROPERTY → gui.battle_control.controllers.consumables.ammo_ctrl.AmmoStatesROCollection.extraShotReloadState (Runtime property descriptor)
- gui.battle_control.controllers.consumables.ammo_ctrl.AmmoStatesROCollection — DECLARES_PROPERTY → gui.battle_control.controllers.consumables.ammo_ctrl.AmmoStatesROCollection.stationaryReloadAmmoState (Runtime property descriptor)
- gui.battle_control.controllers.consumables.ammo_ctrl.AmmoStatesROCollection — DECLARES_PROPERTY → gui.battle_control.controllers.consumables.ammo_ctrl.AmmoStatesROCollection.temperatureGunAmmoState (Runtime property descriptor)
- gui.battle_control.controllers.consumables.ammo_ctrl.AmmoStatesROCollection — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.battle_control.controllers.consumables.ammo_ctrl.AmmoStatesRWCollection — DECLARES_METHOD → gui.battle_control.controllers.consumables.ammo_ctrl.AmmoStatesRWCollection.clear (Runtime class dictionary)
- gui.battle_control.controllers.consumables.ammo_ctrl.AmmoStatesRWCollection — DECLARES_METHOD → gui.battle_control.controllers.consumables.ammo_ctrl.AmmoStatesRWCollection.getReadOnlyCopy (Runtime class dictionary)
- gui.battle_control.controllers.consumables.ammo_ctrl.AmmoStatesRWCollection — DECLARES_METHOD → gui.battle_control.controllers.consumables.ammo_ctrl.AmmoStatesRWCollection.setAmmoStates (Runtime class dictionary)
- gui.battle_control.controllers.consumables.ammo_ctrl.AmmoStatesRWCollection — DECLARES_PROPERTY → gui.battle_control.controllers.consumables.ammo_ctrl.AmmoStatesRWCollection.ammoStates (Runtime property descriptor)
- gui.battle_control.controllers.consumables.ammo_ctrl.AmmoStatesRWCollection — INHERITS → gui.battle_control.components_states.ammo.collections.AmmoStatesROCollection (Runtime class __bases__)
- gui.battle_control.controllers.consumables.ammo_ctrl.AutoReloadingBoostStates — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.battle_control.controllers.consumables.ammo_ctrl.BATTLE_CTRL_ID — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.battle_control.controllers.consumables.ammo_ctrl.BONUS_CAPS — DECLARES_METHOD → gui.battle_control.controllers.consumables.ammo_ctrl.BONUS_CAPS.check (Runtime class dictionary)
- gui.battle_control.controllers.consumables.ammo_ctrl.BONUS_CAPS — DECLARES_METHOD → gui.battle_control.controllers.consumables.ammo_ctrl.BONUS_CAPS.checkAll (Runtime class dictionary)
- gui.battle_control.controllers.consumables.ammo_ctrl.BONUS_CAPS — DECLARES_METHOD → gui.battle_control.controllers.consumables.ammo_ctrl.BONUS_CAPS.checkAny (Runtime class dictionary)
- gui.battle_control.controllers.consumables.ammo_ctrl.BONUS_CAPS — DECLARES_METHOD → gui.battle_control.controllers.consumables.ammo_ctrl.BONUS_CAPS.get (Runtime class dictionary)
- gui.battle_control.controllers.consumables.ammo_ctrl.BONUS_CAPS — DECLARES_METHOD → gui.battle_control.controllers.consumables.ammo_ctrl.BONUS_CAPS.init (Runtime class dictionary)
- gui.battle_control.controllers.consumables.ammo_ctrl.CANT_SHOOT_ERROR — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.battle_control.controllers.consumables.ammo_ctrl.CONST_CONTAINER — DECLARES_METHOD → gui.battle_control.controllers.consumables.ammo_ctrl.CONST_CONTAINER.ALL (Runtime class dictionary)
- gui.battle_control.controllers.consumables.ammo_ctrl.CONST_CONTAINER — DECLARES_METHOD → gui.battle_control.controllers.consumables.ammo_ctrl.CONST_CONTAINER._CONST_CONTAINER__doInit (Runtime class dictionary)
- gui.battle_control.controllers.consumables.ammo_ctrl.CONST_CONTAINER — DECLARES_METHOD → gui.battle_control.controllers.consumables.ammo_ctrl.CONST_CONTAINER.getIterator (Runtime class dictionary)
- gui.battle_control.controllers.consumables.ammo_ctrl.CONST_CONTAINER — DECLARES_METHOD → gui.battle_control.controllers.consumables.ammo_ctrl.CONST_CONTAINER.getKeyByValue (Runtime class dictionary)
- gui.battle_control.controllers.consumables.ammo_ctrl.CONST_CONTAINER — DECLARES_METHOD → gui.battle_control.controllers.consumables.ammo_ctrl.CONST_CONTAINER.hasKey (Runtime class dictionary)
- gui.battle_control.controllers.consumables.ammo_ctrl.CONST_CONTAINER — DECLARES_METHOD → gui.battle_control.controllers.consumables.ammo_ctrl.CONST_CONTAINER.hasValue (Runtime class dictionary)
- gui.battle_control.controllers.consumables.ammo_ctrl.CONST_CONTAINER — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.battle_control.controllers.consumables.ammo_ctrl.ExtraShotClipStates — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.battle_control.controllers.consumables.ammo_ctrl.IAmmoListener — DECLARES_METHOD → gui.battle_control.controllers.consumables.ammo_ctrl.IAmmoListener.handleAmmoKey (Runtime class dictionary)
- gui.battle_control.controllers.consumables.ammo_ctrl.IAmmoListener — DECLARES_METHOD → gui.battle_control.controllers.consumables.ammo_ctrl.IAmmoListener.setCurrentShellCD (Runtime class dictionary)
- gui.battle_control.controllers.consumables.ammo_ctrl.IAmmoListener — DECLARES_METHOD → gui.battle_control.controllers.consumables.ammo_ctrl.IAmmoListener.setNextShellCD (Runtime class dictionary)
- gui.battle_control.controllers.consumables.ammo_ctrl.IAmmoListener — DECLARES_PROPERTY → gui.battle_control.controllers.consumables.ammo_ctrl.IAmmoListener.isActive (Runtime property descriptor)
- gui.battle_control.controllers.consumables.ammo_ctrl.IAmmoListener — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.battle_control.controllers.consumables.ammo_ctrl.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.controllers.consumables.ammo_ctrl.IBattleSessionProvider.addArenaCtrl (Runtime class dictionary)
- gui.battle_control.controllers.consumables.ammo_ctrl.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.controllers.consumables.ammo_ctrl.IBattleSessionProvider.addHitDirection (Runtime class dictionary)
- gui.battle_control.controllers.consumables.ammo_ctrl.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.controllers.consumables.ammo_ctrl.IBattleSessionProvider.addViewComponent (Runtime class dictionary)
- gui.battle_control.controllers.consumables.ammo_ctrl.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.controllers.consumables.ammo_ctrl.IBattleSessionProvider.exit (Runtime class dictionary)
- gui.battle_control.controllers.consumables.ammo_ctrl.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.controllers.consumables.ammo_ctrl.IBattleSessionProvider.getArenaDP (Runtime class dictionary)
- gui.battle_control.controllers.consumables.ammo_ctrl.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.controllers.consumables.ammo_ctrl.IBattleSessionProvider.getCtx (Runtime class dictionary)
- gui.battle_control.controllers.consumables.ammo_ctrl.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.controllers.consumables.ammo_ctrl.IBattleSessionProvider.getExitResult (Runtime class dictionary)
- gui.battle_control.controllers.consumables.ammo_ctrl.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.controllers.consumables.ammo_ctrl.IBattleSessionProvider.handleContexChatCommand (Runtime class dictionary)
- gui.battle_control.controllers.consumables.ammo_ctrl.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.controllers.consumables.ammo_ctrl.IBattleSessionProvider.handleShortcutChatCommand (Runtime class dictionary)
- gui.battle_control.controllers.consumables.ammo_ctrl.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.controllers.consumables.ammo_ctrl.IBattleSessionProvider.invalidateVehicleState (Runtime class dictionary)
- gui.battle_control.controllers.consumables.ammo_ctrl.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.controllers.consumables.ammo_ctrl.IBattleSessionProvider.movingToRespawnBase (Runtime class dictionary)
- gui.battle_control.controllers.consumables.ammo_ctrl.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.controllers.consumables.ammo_ctrl.IBattleSessionProvider.registerViewComponents (Runtime class dictionary)
- gui.battle_control.controllers.consumables.ammo_ctrl.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.controllers.consumables.ammo_ctrl.IBattleSessionProvider.registerViewComponentsCtrl (Runtime class dictionary)
- gui.battle_control.controllers.consumables.ammo_ctrl.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.controllers.consumables.ammo_ctrl.IBattleSessionProvider.removeArenaCtrl (Runtime class dictionary)
- gui.battle_control.controllers.consumables.ammo_ctrl.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.controllers.consumables.ammo_ctrl.IBattleSessionProvider.removeViewComponent (Runtime class dictionary)
- gui.battle_control.controllers.consumables.ammo_ctrl.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.controllers.consumables.ammo_ctrl.IBattleSessionProvider.repairPointAction (Runtime class dictionary)
- gui.battle_control.controllers.consumables.ammo_ctrl.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.controllers.consumables.ammo_ctrl.IBattleSessionProvider.sendRequest (Runtime class dictionary)
- gui.battle_control.controllers.consumables.ammo_ctrl.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.controllers.consumables.ammo_ctrl.IBattleSessionProvider.setPlayerVehicle (Runtime class dictionary)
- gui.battle_control.controllers.consumables.ammo_ctrl.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.controllers.consumables.ammo_ctrl.IBattleSessionProvider.setVehicleHealth (Runtime class dictionary)
- gui.battle_control.controllers.consumables.ammo_ctrl.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.controllers.consumables.ammo_ctrl.IBattleSessionProvider.start (Runtime class dictionary)
- gui.battle_control.controllers.consumables.ammo_ctrl.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.controllers.consumables.ammo_ctrl.IBattleSessionProvider.startVehicleVisual (Runtime class dictionary)
- gui.battle_control.controllers.consumables.ammo_ctrl.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.controllers.consumables.ammo_ctrl.IBattleSessionProvider.stop (Runtime class dictionary)
- gui.battle_control.controllers.consumables.ammo_ctrl.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.controllers.consumables.ammo_ctrl.IBattleSessionProvider.stopVehicleVisual (Runtime class dictionary)
- gui.battle_control.controllers.consumables.ammo_ctrl.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.controllers.consumables.ammo_ctrl.IBattleSessionProvider.switchToPostmortem (Runtime class dictionary)
- gui.battle_control.controllers.consumables.ammo_ctrl.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.controllers.consumables.ammo_ctrl.IBattleSessionProvider.switchVehicle (Runtime class dictionary)
- gui.battle_control.controllers.consumables.ammo_ctrl.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.controllers.consumables.ammo_ctrl.IBattleSessionProvider.updateAvatarPrivateStats (Runtime class dictionary)
- gui.battle_control.controllers.consumables.ammo_ctrl.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.controllers.consumables.ammo_ctrl.IBattleSessionProvider.updateObservedVehicleData (Runtime class dictionary)
- gui.battle_control.controllers.consumables.ammo_ctrl.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.controllers.consumables.ammo_ctrl.IBattleSessionProvider.updateVehicleEffects (Runtime class dictionary)
- gui.battle_control.controllers.consumables.ammo_ctrl.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.controllers.consumables.ammo_ctrl.IBattleSessionProvider.updateVehicleQuickShellChanger (Runtime class dictionary)
- gui.battle_control.controllers.consumables.ammo_ctrl.IBattleSessionProvider — DECLARES_PROPERTY → gui.battle_control.controllers.consumables.ammo_ctrl.IBattleSessionProvider.arenaVisitor (Runtime property descriptor)
- gui.battle_control.controllers.consumables.ammo_ctrl.IBattleSessionProvider — DECLARES_PROPERTY → gui.battle_control.controllers.consumables.ammo_ctrl.IBattleSessionProvider.battleCache (Runtime property descriptor)
- gui.battle_control.controllers.consumables.ammo_ctrl.IBattleSessionProvider — DECLARES_PROPERTY → gui.battle_control.controllers.consumables.ammo_ctrl.IBattleSessionProvider.dynamic (Runtime property descriptor)
- gui.battle_control.controllers.consumables.ammo_ctrl.IBattleSessionProvider — DECLARES_PROPERTY → gui.battle_control.controllers.consumables.ammo_ctrl.IBattleSessionProvider.invitations (Runtime property descriptor)
- gui.battle_control.controllers.consumables.ammo_ctrl.IBattleSessionProvider — DECLARES_PROPERTY → gui.battle_control.controllers.consumables.ammo_ctrl.IBattleSessionProvider.isReplayPlaying (Runtime property descriptor)
- gui.battle_control.controllers.consumables.ammo_ctrl.IBattleSessionProvider — DECLARES_PROPERTY → gui.battle_control.controllers.consumables.ammo_ctrl.IBattleSessionProvider.shared (Runtime property descriptor)
- gui.battle_control.controllers.consumables.ammo_ctrl.IBattleSessionProvider — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.battle_control.controllers.consumables.ammo_ctrl.IGunReloadingSnapshot — DECLARES_METHOD → gui.battle_control.controllers.consumables.ammo_ctrl.IGunReloadingSnapshot.clear (Runtime class dictionary)
- gui.battle_control.controllers.consumables.ammo_ctrl.IGunReloadingSnapshot — DECLARES_METHOD → gui.battle_control.controllers.consumables.ammo_ctrl.IGunReloadingSnapshot.getActualValue (Runtime class dictionary)
- gui.battle_control.controllers.consumables.ammo_ctrl.IGunReloadingSnapshot — DECLARES_METHOD → gui.battle_control.controllers.consumables.ammo_ctrl.IGunReloadingSnapshot.getBaseValue (Runtime class dictionary)
- gui.battle_control.controllers.consumables.ammo_ctrl.IGunReloadingSnapshot — DECLARES_METHOD → gui.battle_control.controllers.consumables.ammo_ctrl.IGunReloadingSnapshot.isReloading (Runtime class dictionary)
- gui.battle_control.controllers.consumables.ammo_ctrl.IGunReloadingSnapshot — DECLARES_METHOD → gui.battle_control.controllers.consumables.ammo_ctrl.IGunReloadingSnapshot.isReloadingFinished (Runtime class dictionary)
- gui.battle_control.controllers.consumables.ammo_ctrl.IGunReloadingSnapshot — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.battle_control.controllers.consumables.ammo_ctrl.IGunReloadingState — DECLARES_METHOD → gui.battle_control.controllers.consumables.ammo_ctrl.IGunReloadingState.getSnapshot (Runtime class dictionary)
- gui.battle_control.controllers.consumables.ammo_ctrl.IGunReloadingState — DECLARES_METHOD → gui.battle_control.controllers.consumables.ammo_ctrl.IGunReloadingState.startPredictedReloading (Runtime class dictionary)
- gui.battle_control.controllers.consumables.ammo_ctrl.IGunReloadingState — DECLARES_METHOD → gui.battle_control.controllers.consumables.ammo_ctrl.IGunReloadingState.stopPredicateReloading (Runtime class dictionary)
- gui.battle_control.controllers.consumables.ammo_ctrl.IGunReloadingState — INHERITS → gui.battle_control.controllers.consumables.ammo_ctrl.IGunReloadingSnapshot (Runtime class __bases__)
- gui.battle_control.controllers.consumables.ammo_ctrl.KPI — DECLARES_METHOD → gui.battle_control.controllers.consumables.ammo_ctrl.KPI.getDescriptionR (Runtime class dictionary)
- gui.battle_control.controllers.consumables.ammo_ctrl.KPI — DECLARES_METHOD → gui.battle_control.controllers.consumables.ammo_ctrl.KPI.getLongDescriptionR (Runtime class dictionary)
- gui.battle_control.controllers.consumables.ammo_ctrl.KPI — DECLARES_PROPERTY → gui.battle_control.controllers.consumables.ammo_ctrl.KPI.isDebuff (Runtime property descriptor)
- gui.battle_control.controllers.consumables.ammo_ctrl.KPI — DECLARES_PROPERTY → gui.battle_control.controllers.consumables.ammo_ctrl.KPI.isPositive (Runtime property descriptor)
- gui.battle_control.controllers.consumables.ammo_ctrl.KPI — DECLARES_PROPERTY → gui.battle_control.controllers.consumables.ammo_ctrl.KPI.name (Runtime property descriptor)
- gui.battle_control.controllers.consumables.ammo_ctrl.KPI — DECLARES_PROPERTY → gui.battle_control.controllers.consumables.ammo_ctrl.KPI.situational (Runtime property descriptor)
- gui.battle_control.controllers.consumables.ammo_ctrl.KPI — DECLARES_PROPERTY → gui.battle_control.controllers.consumables.ammo_ctrl.KPI.specValue (Runtime property descriptor)
- gui.battle_control.controllers.consumables.ammo_ctrl.KPI — DECLARES_PROPERTY → gui.battle_control.controllers.consumables.ammo_ctrl.KPI.type (Runtime property descriptor)
- gui.battle_control.controllers.consumables.ammo_ctrl.KPI — DECLARES_PROPERTY → gui.battle_control.controllers.consumables.ammo_ctrl.KPI.value (Runtime property descriptor)
- gui.battle_control.controllers.consumables.ammo_ctrl.KPI — DECLARES_PROPERTY → gui.battle_control.controllers.consumables.ammo_ctrl.KPI.vehicleTypes (Runtime property descriptor)
- gui.battle_control.controllers.consumables.ammo_ctrl.KPI — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.battle_control.controllers.consumables.ammo_ctrl.MethodsRules — DECLARES_METHOD → gui.battle_control.controllers.consumables.ammo_ctrl.MethodsRules.clear (Runtime class dictionary)
- gui.battle_control.controllers.consumables.ammo_ctrl.MethodsRules — DECLARES_METHOD → gui.battle_control.controllers.consumables.ammo_ctrl.MethodsRules.delay (Runtime class dictionary)
- gui.battle_control.controllers.consumables.ammo_ctrl.MethodsRules — DECLARES_METHOD → gui.battle_control.controllers.consumables.ammo_ctrl.MethodsRules.isDelayerProcessed (Runtime class dictionary)
- gui.battle_control.controllers.consumables.ammo_ctrl.MethodsRules — DECLARES_METHOD → gui.battle_control.controllers.consumables.ammo_ctrl.MethodsRules.isSkipable (Runtime class dictionary)
- gui.battle_control.controllers.consumables.ammo_ctrl.MethodsRules — DECLARES_METHOD → gui.battle_control.controllers.consumables.ammo_ctrl.MethodsRules.processDelayer (Runtime class dictionary)
- gui.battle_control.controllers.consumables.ammo_ctrl.MethodsRules — DECLARES_METHOD → gui.battle_control.controllers.consumables.ammo_ctrl.MethodsRules.skip (Runtime class dictionary)
- gui.battle_control.controllers.consumables.ammo_ctrl.MethodsRules — DECLARES_METHOD → gui.battle_control.controllers.consumables.ammo_ctrl.MethodsRules.skipListenerNotification (Runtime class dictionary)
- gui.battle_control.controllers.consumables.ammo_ctrl.MethodsRules — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.battle_control.controllers.consumables.ammo_ctrl.ReloadEffectStrategy — DECLARES_METHOD → gui.battle_control.controllers.consumables.ammo_ctrl.ReloadEffectStrategy._ReloadEffectStrategy__reloadStartEffect (Runtime class dictionary)
- gui.battle_control.controllers.consumables.ammo_ctrl.ReloadEffectStrategy — DECLARES_METHOD → gui.battle_control.controllers.consumables.ammo_ctrl.ReloadEffectStrategy.getGunReloadType (Runtime class dictionary)
- gui.battle_control.controllers.consumables.ammo_ctrl.ReloadEffectStrategy — DECLARES_METHOD → gui.battle_control.controllers.consumables.ammo_ctrl.ReloadEffectStrategy.getRelloadEffect (Runtime class dictionary)
- gui.battle_control.controllers.consumables.ammo_ctrl.ReloadEffectStrategy — DECLARES_METHOD → gui.battle_control.controllers.consumables.ammo_ctrl.ReloadEffectStrategy.onAmmoStatesInfoUpdate (Runtime class dictionary)
- gui.battle_control.controllers.consumables.ammo_ctrl.ReloadEffectStrategy — DECLARES_METHOD → gui.battle_control.controllers.consumables.ammo_ctrl.ReloadEffectStrategy.onClipLoad (Runtime class dictionary)
- gui.battle_control.controllers.consumables.ammo_ctrl.ReloadEffectStrategy — DECLARES_METHOD → gui.battle_control.controllers.consumables.ammo_ctrl.ReloadEffectStrategy.reloadEnd (Runtime class dictionary)
- gui.battle_control.controllers.consumables.ammo_ctrl.ReloadEffectStrategy — DECLARES_METHOD → gui.battle_control.controllers.consumables.ammo_ctrl.ReloadEffectStrategy.shotFail (Runtime class dictionary)
- gui.battle_control.controllers.consumables.ammo_ctrl.ReloadEffectStrategy — DECLARES_METHOD → gui.battle_control.controllers.consumables.ammo_ctrl.ReloadEffectStrategy.start (Runtime class dictionary)
- gui.battle_control.controllers.consumables.ammo_ctrl.ReloadEffectStrategy — DECLARES_METHOD → gui.battle_control.controllers.consumables.ammo_ctrl.ReloadEffectStrategy.stop (Runtime class dictionary)
- gui.battle_control.controllers.consumables.ammo_ctrl.ReloadEffectStrategy — DECLARES_METHOD → gui.battle_control.controllers.consumables.ammo_ctrl.ReloadEffectStrategy.updateReloadTime (Runtime class dictionary)
- gui.battle_control.controllers.consumables.ammo_ctrl.ReloadEffectStrategy — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.battle_control.controllers.consumables.ammo_ctrl.ReloadRestriction — DECLARES_METHOD → gui.battle_control.controllers.consumables.ammo_ctrl.ReloadRestriction.getBy (Runtime class dictionary)
- gui.battle_control.controllers.consumables.ammo_ctrl.ReloadRestriction — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.battle_control.controllers.consumables.ammo_ctrl.ReloadingTimeSnapshot — DECLARES_METHOD → gui.battle_control.controllers.consumables.ammo_ctrl.ReloadingTimeSnapshot._ReloadingTimeSnapshot__getTimePassedFrom (Runtime class dictionary)
- gui.battle_control.controllers.consumables.ammo_ctrl.ReloadingTimeSnapshot — DECLARES_METHOD → gui.battle_control.controllers.consumables.ammo_ctrl.ReloadingTimeSnapshot.clear (Runtime class dictionary)
- gui.battle_control.controllers.consumables.ammo_ctrl.ReloadingTimeSnapshot — DECLARES_METHOD → gui.battle_control.controllers.consumables.ammo_ctrl.ReloadingTimeSnapshot.getActualValue (Runtime class dictionary)
- gui.battle_control.controllers.consumables.ammo_ctrl.ReloadingTimeSnapshot — DECLARES_METHOD → gui.battle_control.controllers.consumables.ammo_ctrl.ReloadingTimeSnapshot.getBaseValue (Runtime class dictionary)
- gui.battle_control.controllers.consumables.ammo_ctrl.ReloadingTimeSnapshot — DECLARES_METHOD → gui.battle_control.controllers.consumables.ammo_ctrl.ReloadingTimeSnapshot.getTimeLeft (Runtime class dictionary)
- gui.battle_control.controllers.consumables.ammo_ctrl.ReloadingTimeSnapshot — DECLARES_METHOD → gui.battle_control.controllers.consumables.ammo_ctrl.ReloadingTimeSnapshot.getTimePassed (Runtime class dictionary)
- gui.battle_control.controllers.consumables.ammo_ctrl.ReloadingTimeSnapshot — DECLARES_METHOD → gui.battle_control.controllers.consumables.ammo_ctrl.ReloadingTimeSnapshot.isReloading (Runtime class dictionary)
- gui.battle_control.controllers.consumables.ammo_ctrl.ReloadingTimeSnapshot — DECLARES_METHOD → gui.battle_control.controllers.consumables.ammo_ctrl.ReloadingTimeSnapshot.isReloadingBlocked (Runtime class dictionary)
- gui.battle_control.controllers.consumables.ammo_ctrl.ReloadingTimeSnapshot — DECLARES_METHOD → gui.battle_control.controllers.consumables.ammo_ctrl.ReloadingTimeSnapshot.isReloadingFinished (Runtime class dictionary)
- gui.battle_control.controllers.consumables.ammo_ctrl.ReloadingTimeSnapshot — INHERITS → gui.battle_control.controllers.consumables.ammo_ctrl.IGunReloadingSnapshot (Runtime class __bases__)
- gui.battle_control.controllers.consumables.ammo_ctrl.ReloadingTimeState — DECLARES_METHOD → gui.battle_control.controllers.consumables.ammo_ctrl.ReloadingTimeState.getSnapshot (Runtime class dictionary)
- gui.battle_control.controllers.consumables.ammo_ctrl.ReloadingTimeState — DECLARES_METHOD → gui.battle_control.controllers.consumables.ammo_ctrl.ReloadingTimeState.setReloadingBlock (Runtime class dictionary)
- gui.battle_control.controllers.consumables.ammo_ctrl.ReloadingTimeState — DECLARES_METHOD → gui.battle_control.controllers.consumables.ammo_ctrl.ReloadingTimeState.setTimes (Runtime class dictionary)
- gui.battle_control.controllers.consumables.ammo_ctrl.ReloadingTimeState — DECLARES_METHOD → gui.battle_control.controllers.consumables.ammo_ctrl.ReloadingTimeState.startPredictedReloading (Runtime class dictionary)
- gui.battle_control.controllers.consumables.ammo_ctrl.ReloadingTimeState — DECLARES_METHOD → gui.battle_control.controllers.consumables.ammo_ctrl.ReloadingTimeState.stopPredicateReloading (Runtime class dictionary)
- gui.battle_control.controllers.consumables.ammo_ctrl.ReloadingTimeState — INHERITS → gui.battle_control.controllers.consumables.ammo_ctrl.IGunReloadingState (Runtime class __bases__)
- gui.battle_control.controllers.consumables.ammo_ctrl.ReloadingTimeState — INHERITS → gui.battle_control.controllers.consumables.ammo_ctrl.ReloadingTimeSnapshot (Runtime class __bases__)
- gui.battle_control.controllers.consumables.ammo_ctrl.ReprInjector — DECLARES_METHOD → gui.battle_control.controllers.consumables.ammo_ctrl.ReprInjector.simple (Runtime class dictionary)
- gui.battle_control.controllers.consumables.ammo_ctrl.ReprInjector — DECLARES_METHOD → gui.battle_control.controllers.consumables.ammo_ctrl.ReprInjector.withParent (Runtime class dictionary)
- gui.battle_control.controllers.consumables.ammo_ctrl.ReprInjector — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.battle_control.controllers.consumables.ammo_ctrl.SHELL_SET_RESULT — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.battle_control.controllers.consumables.ammo_ctrl.STATIONARY_RELOAD_STATE — DECLARES_METHOD → gui.battle_control.controllers.consumables.ammo_ctrl.STATIONARY_RELOAD_STATE.toString (Runtime class dictionary)
- gui.battle_control.controllers.consumables.ammo_ctrl.StationaryReloadAmmoState — DECLARES_METHOD → gui.battle_control.controllers.consumables.ammo_ctrl.StationaryReloadAmmoState.fromComponentStatus (Runtime class dictionary)
- gui.battle_control.controllers.consumables.ammo_ctrl.StationaryReloadAmmoState — DECLARES_METHOD → gui.battle_control.controllers.consumables.ammo_ctrl.StationaryReloadAmmoState.getShootPossibility (Runtime class dictionary)
- gui.battle_control.controllers.consumables.ammo_ctrl.StationaryReloadAmmoState — DECLARES_METHOD → gui.battle_control.controllers.consumables.ammo_ctrl.StationaryReloadAmmoState.getSpecialReloadMessage (Runtime class dictionary)
- gui.battle_control.controllers.consumables.ammo_ctrl.StationaryReloadAmmoState — DECLARES_METHOD → gui.battle_control.controllers.consumables.ammo_ctrl.StationaryReloadAmmoState.isReloadingBlocked (Runtime class dictionary)
- gui.battle_control.controllers.consumables.ammo_ctrl.StationaryReloadAmmoState — DECLARES_PROPERTY → gui.battle_control.controllers.consumables.ammo_ctrl.StationaryReloadAmmoState.stationaryBaseTime (Runtime property descriptor)
- gui.battle_control.controllers.consumables.ammo_ctrl.StationaryReloadAmmoState — DECLARES_PROPERTY → gui.battle_control.controllers.consumables.ammo_ctrl.StationaryReloadAmmoState.stationaryReloadState (Runtime property descriptor)
- gui.battle_control.controllers.consumables.ammo_ctrl.StationaryReloadAmmoState — DECLARES_PROPERTY → gui.battle_control.controllers.consumables.ammo_ctrl.StationaryReloadAmmoState.stationaryTimeLeft (Runtime property descriptor)
- gui.battle_control.controllers.consumables.ammo_ctrl.StationaryReloadAmmoState — INHERITS → gui.battle_control.components_states.ammo.states.DefaultComponentAmmoState (Runtime class __bases__)
- gui.battle_control.controllers.consumables.ammo_ctrl.VehicleBuilder — DECLARES_METHOD → gui.battle_control.controllers.consumables.ammo_ctrl.VehicleBuilder._VehicleBuilder__assertNotSet (Runtime class dictionary)
- gui.battle_control.controllers.consumables.ammo_ctrl.VehicleBuilder — DECLARES_METHOD → gui.battle_control.controllers.consumables.ammo_ctrl.VehicleBuilder._VehicleBuilder__getUnpackedPostProgressionActionCDs (Runtime class dictionary)
- gui.battle_control.controllers.consumables.ammo_ctrl.VehicleBuilder — DECLARES_METHOD → gui.battle_control.controllers.consumables.ammo_ctrl.VehicleBuilder._VehicleBuilder__setExtData (Runtime class dictionary)
- gui.battle_control.controllers.consumables.ammo_ctrl.VehicleBuilder — DECLARES_METHOD → gui.battle_control.controllers.consumables.ammo_ctrl.VehicleBuilder._VehicleBuilder__setInvData (Runtime class dictionary)
- gui.battle_control.controllers.consumables.ammo_ctrl.VehicleBuilder — DECLARES_METHOD → gui.battle_control.controllers.consumables.ammo_ctrl.VehicleBuilder._VehicleBuilder__updateInvData (Runtime class dictionary)
- gui.battle_control.controllers.consumables.ammo_ctrl.VehicleBuilder — DECLARES_METHOD → gui.battle_control.controllers.consumables.ammo_ctrl.VehicleBuilder.getResult (Runtime class dictionary)
- gui.battle_control.controllers.consumables.ammo_ctrl.VehicleBuilder — DECLARES_METHOD → gui.battle_control.controllers.consumables.ammo_ctrl.VehicleBuilder.setAmmunitionSetups (Runtime class dictionary)
- gui.battle_control.controllers.consumables.ammo_ctrl.VehicleBuilder — DECLARES_METHOD → gui.battle_control.controllers.consumables.ammo_ctrl.VehicleBuilder.setCrew (Runtime class dictionary)
- gui.battle_control.controllers.consumables.ammo_ctrl.VehicleBuilder — DECLARES_METHOD → gui.battle_control.controllers.consumables.ammo_ctrl.VehicleBuilder.setModifiers (Runtime class dictionary)
- gui.battle_control.controllers.consumables.ammo_ctrl.VehicleBuilder — DECLARES_METHOD → gui.battle_control.controllers.consumables.ammo_ctrl.VehicleBuilder.setPostProgressionState (Runtime class dictionary)
- gui.battle_control.controllers.consumables.ammo_ctrl.VehicleBuilder — DECLARES_METHOD → gui.battle_control.controllers.consumables.ammo_ctrl.VehicleBuilder.setRoleSlot (Runtime class dictionary)
- gui.battle_control.controllers.consumables.ammo_ctrl.VehicleBuilder — DECLARES_METHOD → gui.battle_control.controllers.consumables.ammo_ctrl.VehicleBuilder.setSettings (Runtime class dictionary)
- gui.battle_control.controllers.consumables.ammo_ctrl.VehicleBuilder — DECLARES_METHOD → gui.battle_control.controllers.consumables.ammo_ctrl.VehicleBuilder.setShells (Runtime class dictionary)
- gui.battle_control.controllers.consumables.ammo_ctrl.VehicleBuilder — DECLARES_METHOD → gui.battle_control.controllers.consumables.ammo_ctrl.VehicleBuilder.setStrCD (Runtime class dictionary)
- gui.battle_control.controllers.consumables.ammo_ctrl.VehicleBuilder — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.battle_control.controllers.consumables.ammo_ctrl.VehicleMechanicKeys — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.battle_control.controllers.consumables.ammo_ctrl.ViewComponentsController — DECLARES_METHOD → gui.battle_control.controllers.consumables.ammo_ctrl.ViewComponentsController.clearViewComponents (Runtime class dictionary)
- gui.battle_control.controllers.consumables.ammo_ctrl.ViewComponentsController — DECLARES_METHOD → gui.battle_control.controllers.consumables.ammo_ctrl.ViewComponentsController.setViewComponents (Runtime class dictionary)
- gui.battle_control.controllers.consumables.ammo_ctrl.ViewComponentsController — INHERITS → gui.battle_control.view_components.IViewComponentsController (Runtime class __bases__)
- gui.battle_control.controllers.consumables.ammo_ctrl._AutoReloadingBoostStateCtrl — DECLARES_METHOD → gui.battle_control.controllers.consumables.ammo_ctrl._AutoReloadingBoostStateCtrl._AutoReloadingBoostStateCtrl__cancelCallback (Runtime class dictionary)
- gui.battle_control.controllers.consumables.ammo_ctrl._AutoReloadingBoostStateCtrl — DECLARES_METHOD → gui.battle_control.controllers.consumables.ammo_ctrl._AutoReloadingBoostStateCtrl._AutoReloadingBoostStateCtrl__getCurrentBoostTimelineState (Runtime class dictionary)
- gui.battle_control.controllers.consumables.ammo_ctrl._AutoReloadingBoostStateCtrl — DECLARES_METHOD → gui.battle_control.controllers.consumables.ammo_ctrl._AutoReloadingBoostStateCtrl._AutoReloadingBoostStateCtrl__getNewState (Runtime class dictionary)
- gui.battle_control.controllers.consumables.ammo_ctrl._AutoReloadingBoostStateCtrl — DECLARES_METHOD → gui.battle_control.controllers.consumables.ammo_ctrl._AutoReloadingBoostStateCtrl._AutoReloadingBoostStateCtrl__onTimeForStateHasCome (Runtime class dictionary)
- gui.battle_control.controllers.consumables.ammo_ctrl._AutoReloadingBoostStateCtrl — DECLARES_METHOD → gui.battle_control.controllers.consumables.ammo_ctrl._AutoReloadingBoostStateCtrl._AutoReloadingBoostStateCtrl__resetWaitingToStart (Runtime class dictionary)
- gui.battle_control.controllers.consumables.ammo_ctrl._AutoReloadingBoostStateCtrl — DECLARES_METHOD → gui.battle_control.controllers.consumables.ammo_ctrl._AutoReloadingBoostStateCtrl._AutoReloadingBoostStateCtrl__scheduleNextState (Runtime class dictionary)
- gui.battle_control.controllers.consumables.ammo_ctrl._AutoReloadingBoostStateCtrl — DECLARES_METHOD → gui.battle_control.controllers.consumables.ammo_ctrl._AutoReloadingBoostStateCtrl._AutoReloadingBoostStateCtrl__updateState (Runtime class dictionary)
- gui.battle_control.controllers.consumables.ammo_ctrl._AutoReloadingBoostStateCtrl — DECLARES_METHOD → gui.battle_control.controllers.consumables.ammo_ctrl._AutoReloadingBoostStateCtrl.clear (Runtime class dictionary)
- gui.battle_control.controllers.consumables.ammo_ctrl._AutoReloadingBoostStateCtrl — DECLARES_METHOD → gui.battle_control.controllers.consumables.ammo_ctrl._AutoReloadingBoostStateCtrl.destroy (Runtime class dictionary)
- gui.battle_control.controllers.consumables.ammo_ctrl._AutoReloadingBoostStateCtrl — DECLARES_METHOD → gui.battle_control.controllers.consumables.ammo_ctrl._AutoReloadingBoostStateCtrl.setReloadingTimeSnapshot (Runtime class dictionary)
- gui.battle_control.controllers.consumables.ammo_ctrl._AutoReloadingBoostStateCtrl — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.battle_control.controllers.consumables.ammo_ctrl._AutoShootsCtrl — DECLARES_METHOD → gui.battle_control.controllers.consumables.ammo_ctrl._AutoShootsCtrl._AutoShootsCtrl__clearCallback (Runtime class dictionary)
- gui.battle_control.controllers.consumables.ammo_ctrl._AutoShootsCtrl — DECLARES_METHOD → gui.battle_control.controllers.consumables.ammo_ctrl._AutoShootsCtrl._AutoShootsCtrl__setCallback (Runtime class dictionary)
- gui.battle_control.controllers.consumables.ammo_ctrl._AutoShootsCtrl — DECLARES_METHOD → gui.battle_control.controllers.consumables.ammo_ctrl._AutoShootsCtrl._AutoShootsCtrl__update (Runtime class dictionary)
- gui.battle_control.controllers.consumables.ammo_ctrl._AutoShootsCtrl — DECLARES_METHOD → gui.battle_control.controllers.consumables.ammo_ctrl._AutoShootsCtrl.destroy (Runtime class dictionary)
- gui.battle_control.controllers.consumables.ammo_ctrl._AutoShootsCtrl — DECLARES_METHOD → gui.battle_control.controllers.consumables.ammo_ctrl._AutoShootsCtrl.process (Runtime class dictionary)
- gui.battle_control.controllers.consumables.ammo_ctrl._AutoShootsCtrl — DECLARES_METHOD → gui.battle_control.controllers.consumables.ammo_ctrl._AutoShootsCtrl.reset (Runtime class dictionary)
- gui.battle_control.controllers.consumables.ammo_ctrl._AutoShootsCtrl — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.battle_control.controllers.consumables.ammo_ctrl._BurstSettings — DECLARES_METHOD → gui.battle_control.controllers.consumables.ammo_ctrl._BurstSettings._asdict (Runtime class dictionary)
- gui.battle_control.controllers.consumables.ammo_ctrl._BurstSettings — DECLARES_METHOD → gui.battle_control.controllers.consumables.ammo_ctrl._BurstSettings._make (Runtime class dictionary)
- gui.battle_control.controllers.consumables.ammo_ctrl._BurstSettings — DECLARES_METHOD → gui.battle_control.controllers.consumables.ammo_ctrl._BurstSettings._replace (Runtime class dictionary)
- gui.battle_control.controllers.consumables.ammo_ctrl._BurstSettings — DECLARES_PROPERTY → gui.battle_control.controllers.consumables.ammo_ctrl._BurstSettings.interval (Runtime property descriptor)
- gui.battle_control.controllers.consumables.ammo_ctrl._BurstSettings — DECLARES_PROPERTY → gui.battle_control.controllers.consumables.ammo_ctrl._BurstSettings.size (Runtime property descriptor)
- gui.battle_control.controllers.consumables.ammo_ctrl._BurstSettings — DECLARES_PROPERTY → gui.battle_control.controllers.consumables.ammo_ctrl._BurstSettings.syncReloading (Runtime property descriptor)
- gui.battle_control.controllers.consumables.ammo_ctrl._BurstSettings — INHERITS → __builtin__.tuple (Runtime class __bases__)
- gui.battle_control.controllers.consumables.ammo_ctrl._ClipSettings — DECLARES_METHOD → gui.battle_control.controllers.consumables.ammo_ctrl._ClipSettings._asdict (Runtime class dictionary)
- gui.battle_control.controllers.consumables.ammo_ctrl._ClipSettings — DECLARES_METHOD → gui.battle_control.controllers.consumables.ammo_ctrl._ClipSettings._make (Runtime class dictionary)
- gui.battle_control.controllers.consumables.ammo_ctrl._ClipSettings — DECLARES_METHOD → gui.battle_control.controllers.consumables.ammo_ctrl._ClipSettings._replace (Runtime class dictionary)
- gui.battle_control.controllers.consumables.ammo_ctrl._ClipSettings — DECLARES_PROPERTY → gui.battle_control.controllers.consumables.ammo_ctrl._ClipSettings.interval (Runtime property descriptor)
- gui.battle_control.controllers.consumables.ammo_ctrl._ClipSettings — DECLARES_PROPERTY → gui.battle_control.controllers.consumables.ammo_ctrl._ClipSettings.size (Runtime property descriptor)
- gui.battle_control.controllers.consumables.ammo_ctrl._ClipSettings — INHERITS → __builtin__.tuple (Runtime class __bases__)
- gui.battle_control.controllers.consumables.ammo_ctrl._DualGunShellChangeTime — DECLARES_METHOD → gui.battle_control.controllers.consumables.ammo_ctrl._DualGunShellChangeTime._asdict (Runtime class dictionary)
- gui.battle_control.controllers.consumables.ammo_ctrl._DualGunShellChangeTime — DECLARES_METHOD → gui.battle_control.controllers.consumables.ammo_ctrl._DualGunShellChangeTime._make (Runtime class dictionary)
- gui.battle_control.controllers.consumables.ammo_ctrl._DualGunShellChangeTime — DECLARES_METHOD → gui.battle_control.controllers.consumables.ammo_ctrl._DualGunShellChangeTime._replace (Runtime class dictionary)
- gui.battle_control.controllers.consumables.ammo_ctrl._DualGunShellChangeTime — DECLARES_PROPERTY → gui.battle_control.controllers.consumables.ammo_ctrl._DualGunShellChangeTime.activeIdx (Runtime property descriptor)
- gui.battle_control.controllers.consumables.ammo_ctrl._DualGunShellChangeTime — DECLARES_PROPERTY → gui.battle_control.controllers.consumables.ammo_ctrl._DualGunShellChangeTime.left (Runtime property descriptor)
- gui.battle_control.controllers.consumables.ammo_ctrl._DualGunShellChangeTime — DECLARES_PROPERTY → gui.battle_control.controllers.consumables.ammo_ctrl._DualGunShellChangeTime.right (Runtime property descriptor)
- gui.battle_control.controllers.consumables.ammo_ctrl._DualGunShellChangeTime — INHERITS → __builtin__.tuple (Runtime class __bases__)
- gui.battle_control.controllers.consumables.ammo_ctrl._GunSettings — DECLARES_METHOD → gui.battle_control.controllers.consumables.ammo_ctrl._GunSettings.fromVehicle (Runtime class dictionary)
- gui.battle_control.controllers.consumables.ammo_ctrl._GunSettings — DECLARES_METHOD → gui.battle_control.controllers.consumables.ammo_ctrl._GunSettings.getClipInterval (Runtime class dictionary)
- gui.battle_control.controllers.consumables.ammo_ctrl._GunSettings — DECLARES_METHOD → gui.battle_control.controllers.consumables.ammo_ctrl._GunSettings.getCrewBoundTotalFactor (Runtime class dictionary)
- gui.battle_control.controllers.consumables.ammo_ctrl._GunSettings — DECLARES_METHOD → gui.battle_control.controllers.consumables.ammo_ctrl._GunSettings.getLastAmmoCount (Runtime class dictionary)
- gui.battle_control.controllers.consumables.ammo_ctrl._GunSettings — DECLARES_METHOD → gui.battle_control.controllers.consumables.ammo_ctrl._GunSettings.getPiercingPower (Runtime class dictionary)
- gui.battle_control.controllers.consumables.ammo_ctrl._GunSettings — DECLARES_METHOD → gui.battle_control.controllers.consumables.ammo_ctrl._GunSettings.getShellChangeFactor (Runtime class dictionary)
- gui.battle_control.controllers.consumables.ammo_ctrl._GunSettings — DECLARES_METHOD → gui.battle_control.controllers.consumables.ammo_ctrl._GunSettings.getShellDescriptor (Runtime class dictionary)
- gui.battle_control.controllers.consumables.ammo_ctrl._GunSettings — DECLARES_METHOD → gui.battle_control.controllers.consumables.ammo_ctrl._GunSettings.getShotIndex (Runtime class dictionary)
- gui.battle_control.controllers.consumables.ammo_ctrl._GunSettings — DECLARES_METHOD → gui.battle_control.controllers.consumables.ammo_ctrl._GunSettings.getShotSpeed (Runtime class dictionary)
- gui.battle_control.controllers.consumables.ammo_ctrl._GunSettings — DECLARES_METHOD → gui.battle_control.controllers.consumables.ammo_ctrl._GunSettings.getTwinGunFactor (Runtime class dictionary)
- gui.battle_control.controllers.consumables.ammo_ctrl._GunSettings — DECLARES_METHOD → gui.battle_control.controllers.consumables.ammo_ctrl._GunSettings.hasAutoBoost (Runtime class dictionary)
- gui.battle_control.controllers.consumables.ammo_ctrl._GunSettings — DECLARES_METHOD → gui.battle_control.controllers.consumables.ammo_ctrl._GunSettings.hasAutoReload (Runtime class dictionary)
- gui.battle_control.controllers.consumables.ammo_ctrl._GunSettings — DECLARES_METHOD → gui.battle_control.controllers.consumables.ammo_ctrl._GunSettings.hasAutoShoot (Runtime class dictionary)
- gui.battle_control.controllers.consumables.ammo_ctrl._GunSettings — DECLARES_METHOD → gui.battle_control.controllers.consumables.ammo_ctrl._GunSettings.hasExtraShot (Runtime class dictionary)
- gui.battle_control.controllers.consumables.ammo_ctrl._GunSettings — DECLARES_METHOD → gui.battle_control.controllers.consumables.ammo_ctrl._GunSettings.hasShellChangeFactor (Runtime class dictionary)
- gui.battle_control.controllers.consumables.ammo_ctrl._GunSettings — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.battle_control.controllers.consumables.ammo_ctrl.cached_property — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.battle_control.controllers.consumables.ammo_ctrl.defaultdict — INHERITS → __builtin__.dict (Runtime class __bases__)
- gui.battle_control.controllers.consumables.ammo_ctrl — EXPOSES_RUNTIME_INSTANCE → BWLogging.BWLogger (Instance found in module global namespace)
- gui.battle_control.controllers.consumables.ammo_ctrl — EXPOSES_RUNTIME_INSTANCE → gui.battle_control.controllers.consumables.ammo_ctrl._GunSettings (Instance found in module global namespace)
- gui.battle_control.controllers.consumables.ammo_ctrl — IMPORTS → BigWorld (Runtime module namespace reference)
- gui.battle_control.controllers.consumables.ammo_ctrl — IMPORTS → CommandMapping (Runtime module namespace reference)
- gui.battle_control.controllers.consumables.ammo_ctrl — IMPORTS → Event (Runtime module namespace reference)
- gui.battle_control.controllers.consumables.ammo_ctrl — IMPORTS → gui.battle_control.avatar_getter (Runtime module namespace reference)
- gui.battle_control.controllers.consumables.ammo_ctrl — IMPORTS → helpers.dependency (Runtime module namespace reference)
- gui.battle_control.controllers.consumables.ammo_ctrl — IMPORTS → items.vehicles (Runtime module namespace reference)
- gui.battle_control.controllers.consumables.ammo_ctrl — IMPORTS → logging (Runtime module namespace reference)
- gui.battle_control.controllers.consumables.ammo_ctrl — IMPORTS → math_utils (Runtime module namespace reference)
- gui.battle_control.controllers.consumables.ammo_ctrl — IMPORTS → typing (Runtime module namespace reference)
- gui.battle_control.controllers.consumables.ammo_ctrl — IMPORTS → weakref (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:06:09Z | runtime_introspection | Read-only REPL inventory: 334 symbols and 322 relationships.
