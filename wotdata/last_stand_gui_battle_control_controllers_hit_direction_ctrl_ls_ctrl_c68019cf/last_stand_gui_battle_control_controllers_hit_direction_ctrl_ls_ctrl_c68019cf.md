# last_stand.gui.battle_control.controllers.hit_direction_ctrl.ls_ctrl runtime API

- Module: last_stand.gui.battle_control.controllers.hit_direction_ctrl.ls_ctrl
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:59:15Z
- Symbols: 47
- Resources: 0

## Runtime symbols

### last_stand.gui.battle_control.controllers.hit_direction_ctrl.ls_ctrl

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "HitData", 
    "HitDirectionController", 
    "HitType", 
    "LSHitDirectionController", 
    "LSHitDirectionControllerPlayer", 
    "LS_ROLE_PREFIX", 
    "absolute_import", 
    "getVehicleRole"
  ]
}

### last_stand.gui.battle_control.controllers.hit_direction_ctrl.ls_ctrl.HitData

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 27, 
  "attribute_names": [
    "_HitData__attackReasonID", 
    "_HitData__attackerVehClassTag", 
    "_HitData__attackerVehName", 
    "_HitData__buildFlags", 
    "_HitData__critFlags", 
    "_HitData__critsCount", 
    "_HitData__damage", 
    "_HitData__friendlyFireMode", 
    "_HitData__hitFlags", 
    "_HitData__playerVehMaxHP", 
    "extend", 
    "getAttackerVehicleClassTag", 
    "getAttackerVehicleName", 
    "getCriticalFlags", 
    "getCritsCount", 
    "getDamage", 
    "getHitFlags", 
    "getPlayerVehicleMaxHP", 
    "isAttackerAlly", 
    "isBattleAbilityConsumable", 
    "isBattleConsumables", 
    "isBlocked", 
    "isCritical", 
    "isDamage", 
    "isFriendlyFire", 
    "isHighExplosive", 
    "isNonPlayerAttackReason"
  ], 
  "bases": [
    "gui.battle_control.controllers.hit_direction_ctrl.hit_data.SimpleHitData"
  ]
}

### last_stand.gui.battle_control.controllers.hit_direction_ctrl.ls_ctrl.HitData._HitData__buildFlags

- Kind: method
- Signature: (attackerID, damage, isAlly, isBlocked, critFlags, isHighExplosive, attackReasonID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.battle_control.controllers.hit_direction_ctrl.ls_ctrl.HitData", 
  "signature_details": {
    "arg_count": 7, 
    "argument_names": [
      "attackerID", 
      "damage", 
      "isAlly", 
      "isBlocked", 
      "critFlags", 
      "isHighExplosive", 
      "attackReasonID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/hit_direction_ctrl/hit_data.py", 
    "first_line": 162, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.battle_control.controllers.hit_direction_ctrl.ls_ctrl.HitData.extend

- Kind: method
- Signature: (self, hitData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.battle_control.controllers.hit_direction_ctrl.ls_ctrl.HitData", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "hitData"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/hit_direction_ctrl/hit_data.py", 
    "first_line": 152, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.battle_control.controllers.hit_direction_ctrl.ls_ctrl.HitData.getAttackerVehicleClassTag

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.battle_control.controllers.hit_direction_ctrl.ls_ctrl.HitData", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/hit_direction_ctrl/hit_data.py", 
    "first_line": 103, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.battle_control.controllers.hit_direction_ctrl.ls_ctrl.HitData.getAttackerVehicleName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.battle_control.controllers.hit_direction_ctrl.ls_ctrl.HitData", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/hit_direction_ctrl/hit_data.py", 
    "first_line": 109, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.battle_control.controllers.hit_direction_ctrl.ls_ctrl.HitData.getCriticalFlags

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.battle_control.controllers.hit_direction_ctrl.ls_ctrl.HitData", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/hit_direction_ctrl/hit_data.py", 
    "first_line": 118, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.battle_control.controllers.hit_direction_ctrl.ls_ctrl.HitData.getCritsCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.battle_control.controllers.hit_direction_ctrl.ls_ctrl.HitData", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/hit_direction_ctrl/hit_data.py", 
    "first_line": 121, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.battle_control.controllers.hit_direction_ctrl.ls_ctrl.HitData.getDamage

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.battle_control.controllers.hit_direction_ctrl.ls_ctrl.HitData", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/hit_direction_ctrl/hit_data.py", 
    "first_line": 112, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.battle_control.controllers.hit_direction_ctrl.ls_ctrl.HitData.getHitFlags

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.battle_control.controllers.hit_direction_ctrl.ls_ctrl.HitData", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/hit_direction_ctrl/hit_data.py", 
    "first_line": 115, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.battle_control.controllers.hit_direction_ctrl.ls_ctrl.HitData.getPlayerVehicleMaxHP

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.battle_control.controllers.hit_direction_ctrl.ls_ctrl.HitData", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/hit_direction_ctrl/hit_data.py", 
    "first_line": 106, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.battle_control.controllers.hit_direction_ctrl.ls_ctrl.HitData.isAttackerAlly

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.battle_control.controllers.hit_direction_ctrl.ls_ctrl.HitData", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/hit_direction_ctrl/hit_data.py", 
    "first_line": 124, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.battle_control.controllers.hit_direction_ctrl.ls_ctrl.HitData.isBattleAbilityConsumable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.battle_control.controllers.hit_direction_ctrl.ls_ctrl.HitData", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/hit_direction_ctrl/hit_data.py", 
    "first_line": 142, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.battle_control.controllers.hit_direction_ctrl.ls_ctrl.HitData.isBattleConsumables

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.battle_control.controllers.hit_direction_ctrl.ls_ctrl.HitData", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/hit_direction_ctrl/hit_data.py", 
    "first_line": 136, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.battle_control.controllers.hit_direction_ctrl.ls_ctrl.HitData.isBlocked

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.battle_control.controllers.hit_direction_ctrl.ls_ctrl.HitData", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/hit_direction_ctrl/hit_data.py", 
    "first_line": 127, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.battle_control.controllers.hit_direction_ctrl.ls_ctrl.HitData.isCritical

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.battle_control.controllers.hit_direction_ctrl.ls_ctrl.HitData", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/hit_direction_ctrl/hit_data.py", 
    "first_line": 130, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.battle_control.controllers.hit_direction_ctrl.ls_ctrl.HitData.isDamage

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.battle_control.controllers.hit_direction_ctrl.ls_ctrl.HitData", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/hit_direction_ctrl/hit_data.py", 
    "first_line": 146, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.battle_control.controllers.hit_direction_ctrl.ls_ctrl.HitData.isFriendlyFire

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.battle_control.controllers.hit_direction_ctrl.ls_ctrl.HitData", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/hit_direction_ctrl/hit_data.py", 
    "first_line": 149, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.battle_control.controllers.hit_direction_ctrl.ls_ctrl.HitData.isHighExplosive

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.battle_control.controllers.hit_direction_ctrl.ls_ctrl.HitData", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/hit_direction_ctrl/hit_data.py", 
    "first_line": 133, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.battle_control.controllers.hit_direction_ctrl.ls_ctrl.HitData.isNonPlayerAttackReason

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.battle_control.controllers.hit_direction_ctrl.ls_ctrl.HitData", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/hit_direction_ctrl/hit_data.py", 
    "first_line": 139, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.battle_control.controllers.hit_direction_ctrl.ls_ctrl.HitDirectionController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 30, 
  "attribute_names": [
    "_HitDirectionController__arenaDP", 
    "_HitDirectionController__callbackIDs", 
    "_HitDirectionController__clearHideCallbacks", 
    "_HitDirectionController__controllingVehicleID", 
    "_HitDirectionController__damageIndicatorAllies", 
    "_HitDirectionController__damageIndicatorCrits", 
    "_HitDirectionController__damageIndicatorExtType", 
    "_HitDirectionController__handleGUIVisibility", 
    "_HitDirectionController__isFriendlyFireMode", 
    "_HitDirectionController__isVisible", 
    "_HitDirectionController__onPostmortemKillerVision", 
    "_HitDirectionController__onSettingsChanged", 
    "_HitDirectionController__onVehicleControlling", 
    "_HitDirectionController__uiHitComponents", 
    "_hideAllHits", 
    "addArtyHitPrediction", 
    "addHit", 
    "artyHitIsPostponed", 
    "clearViewComponents", 
    "getControllerID", 
    "getHit", 
    "isVisible", 
    "lobbyContext", 
    "removeArtyHitPrediction", 
    "sessionProvider", 
    "setViewComponents", 
    "setVisible", 
    "settingsCore", 
    "startControl", 
    "stopControl"
  ], 
  "bases": [
    "gui.battle_control.view_components.IViewComponentsController"
  ]
}

### last_stand.gui.battle_control.controllers.hit_direction_ctrl.ls_ctrl.HitDirectionController._HitDirectionController__clearHideCallbacks

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.battle_control.controllers.hit_direction_ctrl.ls_ctrl.HitDirectionController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/hit_direction_ctrl/ctrl.py", 
    "first_line": 187, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.battle_control.controllers.hit_direction_ctrl.ls_ctrl.HitDirectionController._HitDirectionController__handleGUIVisibility

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.battle_control.controllers.hit_direction_ctrl.ls_ctrl.HitDirectionController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/hit_direction_ctrl/ctrl.py", 
    "first_line": 191, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.battle_control.controllers.hit_direction_ctrl.ls_ctrl.HitDirectionController._HitDirectionController__isFriendlyFireMode

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.battle_control.controllers.hit_direction_ctrl.ls_ctrl.HitDirectionController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/hit_direction_ctrl/ctrl.py", 
    "first_line": 182, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.battle_control.controllers.hit_direction_ctrl.ls_ctrl.HitDirectionController._HitDirectionController__onPostmortemKillerVision

- Kind: method
- Signature: (self, killerVehicleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.battle_control.controllers.hit_direction_ctrl.ls_ctrl.HitDirectionController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "killerVehicleID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/hit_direction_ctrl/ctrl.py", 
    "first_line": 198, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.battle_control.controllers.hit_direction_ctrl.ls_ctrl.HitDirectionController._HitDirectionController__onSettingsChanged

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.battle_control.controllers.hit_direction_ctrl.ls_ctrl.HitDirectionController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "diff"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/hit_direction_ctrl/ctrl.py", 
    "first_line": 194, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.battle_control.controllers.hit_direction_ctrl.ls_ctrl.HitDirectionController._HitDirectionController__onVehicleControlling

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.battle_control.controllers.hit_direction_ctrl.ls_ctrl.HitDirectionController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicle"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/hit_direction_ctrl/ctrl.py", 
    "first_line": 204, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.battle_control.controllers.hit_direction_ctrl.ls_ctrl.HitDirectionController._hideAllHits

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.battle_control.controllers.hit_direction_ctrl.ls_ctrl.HitDirectionController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/hit_direction_ctrl/ctrl.py", 
    "first_line": 175, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.battle_control.controllers.hit_direction_ctrl.ls_ctrl.HitDirectionController.addArtyHitPrediction

- Kind: method
- Signature: (self, yaw)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.battle_control.controllers.hit_direction_ctrl.ls_ctrl.HitDirectionController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "yaw"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/hit_direction_ctrl/ctrl.py", 
    "first_line": 144, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.battle_control.controllers.hit_direction_ctrl.ls_ctrl.HitDirectionController.addHit

- Kind: method
- Signature: (self, hitDirYaw, attackerID, damage, isBlocked, critFlags, isHighExplosive, damagedID, attackReasonID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.battle_control.controllers.hit_direction_ctrl.ls_ctrl.HitDirectionController", 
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
    "filename": "scripts/client/gui/battle_control/controllers/hit_direction_ctrl/ctrl.py", 
    "first_line": 124, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.battle_control.controllers.hit_direction_ctrl.ls_ctrl.HitDirectionController.artyHitIsPostponed

- Kind: method
- Signature: (self, yaw)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.battle_control.controllers.hit_direction_ctrl.ls_ctrl.HitDirectionController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "yaw"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/hit_direction_ctrl/ctrl.py", 
    "first_line": 171, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.battle_control.controllers.hit_direction_ctrl.ls_ctrl.HitDirectionController.clearViewComponents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.battle_control.controllers.hit_direction_ctrl.ls_ctrl.HitDirectionController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/hit_direction_ctrl/ctrl.py", 
    "first_line": 120, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.battle_control.controllers.hit_direction_ctrl.ls_ctrl.HitDirectionController.getControllerID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.battle_control.controllers.hit_direction_ctrl.ls_ctrl.HitDirectionController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/hit_direction_ctrl/ctrl.py", 
    "first_line": 52, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.battle_control.controllers.hit_direction_ctrl.ls_ctrl.HitDirectionController.getHit

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.battle_control.controllers.hit_direction_ctrl.ls_ctrl.HitDirectionController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "idx", 
      "hitType"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "<default:gui.battle_control.controllers.hit_direction_ctrl.base.HitType>"
    ], 
    "filename": "scripts/client/gui/battle_control/controllers/hit_direction_ctrl/ctrl.py", 
    "first_line": 85, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.battle_control.controllers.hit_direction_ctrl.ls_ctrl.HitDirectionController.isVisible

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.battle_control.controllers.hit_direction_ctrl.ls_ctrl.HitDirectionController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/hit_direction_ctrl/ctrl.py", 
    "first_line": 88, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.battle_control.controllers.hit_direction_ctrl.ls_ctrl.HitDirectionController.removeArtyHitPrediction

- Kind: method
- Signature: (self, yaw)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.battle_control.controllers.hit_direction_ctrl.ls_ctrl.HitDirectionController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "yaw"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/hit_direction_ctrl/ctrl.py", 
    "first_line": 160, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.battle_control.controllers.hit_direction_ctrl.ls_ctrl.HitDirectionController.setViewComponents

- Kind: method
- Signature: (self, *components)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.battle_control.controllers.hit_direction_ctrl.ls_ctrl.HitDirectionController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/hit_direction_ctrl/ctrl.py", 
    "first_line": 97, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### last_stand.gui.battle_control.controllers.hit_direction_ctrl.ls_ctrl.HitDirectionController.setVisible

- Kind: method
- Signature: (self, flag)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.battle_control.controllers.hit_direction_ctrl.ls_ctrl.HitDirectionController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "flag"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/hit_direction_ctrl/ctrl.py", 
    "first_line": 91, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.battle_control.controllers.hit_direction_ctrl.ls_ctrl.HitDirectionController.startControl

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.battle_control.controllers.hit_direction_ctrl.ls_ctrl.HitDirectionController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/hit_direction_ctrl/ctrl.py", 
    "first_line": 55, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.battle_control.controllers.hit_direction_ctrl.ls_ctrl.HitDirectionController.stopControl

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.battle_control.controllers.hit_direction_ctrl.ls_ctrl.HitDirectionController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/hit_direction_ctrl/ctrl.py", 
    "first_line": 63, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.battle_control.controllers.hit_direction_ctrl.ls_ctrl.HitType

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "ARTY_HIT_PREDICTION", 
    "HIT_DAMAGE", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### last_stand.gui.battle_control.controllers.hit_direction_ctrl.ls_ctrl.LSHitDirectionController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "addHit"
  ], 
  "bases": [
    "gui.battle_control.controllers.hit_direction_ctrl.ctrl.HitDirectionController"
  ]
}

### last_stand.gui.battle_control.controllers.hit_direction_ctrl.ls_ctrl.LSHitDirectionController.addHit

- Kind: method
- Signature: (self, hitDirYaw, attackerID, damage, isBlocked, critFlags, isHighExplosive, damagedID, attackReasonID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.battle_control.controllers.hit_direction_ctrl.ls_ctrl.LSHitDirectionController", 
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
    "filename": "last_stand/scripts/client/last_stand/gui/battle_control/controllers/hit_direction_ctrl/ls_ctrl.py", 
    "first_line": 10, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.battle_control.controllers.hit_direction_ctrl.ls_ctrl.LSHitDirectionControllerPlayer

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "stopControl"
  ], 
  "bases": [
    "last_stand.gui.battle_control.controllers.hit_direction_ctrl.ls_ctrl.LSHitDirectionController"
  ]
}

### last_stand.gui.battle_control.controllers.hit_direction_ctrl.ls_ctrl.LSHitDirectionControllerPlayer.stopControl

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.battle_control.controllers.hit_direction_ctrl.ls_ctrl.LSHitDirectionControllerPlayer", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/battle_control/controllers/hit_direction_ctrl/ls_ctrl.py", 
    "first_line": 43, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.battle_control.controllers.hit_direction_ctrl.ls_ctrl.LS_ROLE_PREFIX

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### last_stand.gui.battle_control.controllers.hit_direction_ctrl.ls_ctrl.getVehicleRole

- Kind: function
- Signature: (vehicleType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "vehicleType"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/ls_vehicle_role_helper.py", 
    "first_line": 9, 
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

- last_stand.gui.battle_control.controllers.hit_direction_ctrl.ls_ctrl.HitData — DECLARES_METHOD → last_stand.gui.battle_control.controllers.hit_direction_ctrl.ls_ctrl.HitData._HitData__buildFlags (Runtime class dictionary)
- last_stand.gui.battle_control.controllers.hit_direction_ctrl.ls_ctrl.HitData — DECLARES_METHOD → last_stand.gui.battle_control.controllers.hit_direction_ctrl.ls_ctrl.HitData.extend (Runtime class dictionary)
- last_stand.gui.battle_control.controllers.hit_direction_ctrl.ls_ctrl.HitData — DECLARES_METHOD → last_stand.gui.battle_control.controllers.hit_direction_ctrl.ls_ctrl.HitData.getAttackerVehicleClassTag (Runtime class dictionary)
- last_stand.gui.battle_control.controllers.hit_direction_ctrl.ls_ctrl.HitData — DECLARES_METHOD → last_stand.gui.battle_control.controllers.hit_direction_ctrl.ls_ctrl.HitData.getAttackerVehicleName (Runtime class dictionary)
- last_stand.gui.battle_control.controllers.hit_direction_ctrl.ls_ctrl.HitData — DECLARES_METHOD → last_stand.gui.battle_control.controllers.hit_direction_ctrl.ls_ctrl.HitData.getCriticalFlags (Runtime class dictionary)
- last_stand.gui.battle_control.controllers.hit_direction_ctrl.ls_ctrl.HitData — DECLARES_METHOD → last_stand.gui.battle_control.controllers.hit_direction_ctrl.ls_ctrl.HitData.getCritsCount (Runtime class dictionary)
- last_stand.gui.battle_control.controllers.hit_direction_ctrl.ls_ctrl.HitData — DECLARES_METHOD → last_stand.gui.battle_control.controllers.hit_direction_ctrl.ls_ctrl.HitData.getDamage (Runtime class dictionary)
- last_stand.gui.battle_control.controllers.hit_direction_ctrl.ls_ctrl.HitData — DECLARES_METHOD → last_stand.gui.battle_control.controllers.hit_direction_ctrl.ls_ctrl.HitData.getHitFlags (Runtime class dictionary)
- last_stand.gui.battle_control.controllers.hit_direction_ctrl.ls_ctrl.HitData — DECLARES_METHOD → last_stand.gui.battle_control.controllers.hit_direction_ctrl.ls_ctrl.HitData.getPlayerVehicleMaxHP (Runtime class dictionary)
- last_stand.gui.battle_control.controllers.hit_direction_ctrl.ls_ctrl.HitData — DECLARES_METHOD → last_stand.gui.battle_control.controllers.hit_direction_ctrl.ls_ctrl.HitData.isAttackerAlly (Runtime class dictionary)
- last_stand.gui.battle_control.controllers.hit_direction_ctrl.ls_ctrl.HitData — DECLARES_METHOD → last_stand.gui.battle_control.controllers.hit_direction_ctrl.ls_ctrl.HitData.isBattleAbilityConsumable (Runtime class dictionary)
- last_stand.gui.battle_control.controllers.hit_direction_ctrl.ls_ctrl.HitData — DECLARES_METHOD → last_stand.gui.battle_control.controllers.hit_direction_ctrl.ls_ctrl.HitData.isBattleConsumables (Runtime class dictionary)
- last_stand.gui.battle_control.controllers.hit_direction_ctrl.ls_ctrl.HitData — DECLARES_METHOD → last_stand.gui.battle_control.controllers.hit_direction_ctrl.ls_ctrl.HitData.isBlocked (Runtime class dictionary)
- last_stand.gui.battle_control.controllers.hit_direction_ctrl.ls_ctrl.HitData — DECLARES_METHOD → last_stand.gui.battle_control.controllers.hit_direction_ctrl.ls_ctrl.HitData.isCritical (Runtime class dictionary)
- last_stand.gui.battle_control.controllers.hit_direction_ctrl.ls_ctrl.HitData — DECLARES_METHOD → last_stand.gui.battle_control.controllers.hit_direction_ctrl.ls_ctrl.HitData.isDamage (Runtime class dictionary)
- last_stand.gui.battle_control.controllers.hit_direction_ctrl.ls_ctrl.HitData — DECLARES_METHOD → last_stand.gui.battle_control.controllers.hit_direction_ctrl.ls_ctrl.HitData.isFriendlyFire (Runtime class dictionary)
- last_stand.gui.battle_control.controllers.hit_direction_ctrl.ls_ctrl.HitData — DECLARES_METHOD → last_stand.gui.battle_control.controllers.hit_direction_ctrl.ls_ctrl.HitData.isHighExplosive (Runtime class dictionary)
- last_stand.gui.battle_control.controllers.hit_direction_ctrl.ls_ctrl.HitData — DECLARES_METHOD → last_stand.gui.battle_control.controllers.hit_direction_ctrl.ls_ctrl.HitData.isNonPlayerAttackReason (Runtime class dictionary)
- last_stand.gui.battle_control.controllers.hit_direction_ctrl.ls_ctrl.HitData — INHERITS → gui.battle_control.controllers.hit_direction_ctrl.hit_data.SimpleHitData (Runtime class __bases__)
- last_stand.gui.battle_control.controllers.hit_direction_ctrl.ls_ctrl.HitDirectionController — DECLARES_METHOD → last_stand.gui.battle_control.controllers.hit_direction_ctrl.ls_ctrl.HitDirectionController._HitDirectionController__clearHideCallbacks (Runtime class dictionary)
- last_stand.gui.battle_control.controllers.hit_direction_ctrl.ls_ctrl.HitDirectionController — DECLARES_METHOD → last_stand.gui.battle_control.controllers.hit_direction_ctrl.ls_ctrl.HitDirectionController._HitDirectionController__handleGUIVisibility (Runtime class dictionary)
- last_stand.gui.battle_control.controllers.hit_direction_ctrl.ls_ctrl.HitDirectionController — DECLARES_METHOD → last_stand.gui.battle_control.controllers.hit_direction_ctrl.ls_ctrl.HitDirectionController._HitDirectionController__isFriendlyFireMode (Runtime class dictionary)
- last_stand.gui.battle_control.controllers.hit_direction_ctrl.ls_ctrl.HitDirectionController — DECLARES_METHOD → last_stand.gui.battle_control.controllers.hit_direction_ctrl.ls_ctrl.HitDirectionController._HitDirectionController__onPostmortemKillerVision (Runtime class dictionary)
- last_stand.gui.battle_control.controllers.hit_direction_ctrl.ls_ctrl.HitDirectionController — DECLARES_METHOD → last_stand.gui.battle_control.controllers.hit_direction_ctrl.ls_ctrl.HitDirectionController._HitDirectionController__onSettingsChanged (Runtime class dictionary)
- last_stand.gui.battle_control.controllers.hit_direction_ctrl.ls_ctrl.HitDirectionController — DECLARES_METHOD → last_stand.gui.battle_control.controllers.hit_direction_ctrl.ls_ctrl.HitDirectionController._HitDirectionController__onVehicleControlling (Runtime class dictionary)
- last_stand.gui.battle_control.controllers.hit_direction_ctrl.ls_ctrl.HitDirectionController — DECLARES_METHOD → last_stand.gui.battle_control.controllers.hit_direction_ctrl.ls_ctrl.HitDirectionController._hideAllHits (Runtime class dictionary)
- last_stand.gui.battle_control.controllers.hit_direction_ctrl.ls_ctrl.HitDirectionController — DECLARES_METHOD → last_stand.gui.battle_control.controllers.hit_direction_ctrl.ls_ctrl.HitDirectionController.addArtyHitPrediction (Runtime class dictionary)
- last_stand.gui.battle_control.controllers.hit_direction_ctrl.ls_ctrl.HitDirectionController — DECLARES_METHOD → last_stand.gui.battle_control.controllers.hit_direction_ctrl.ls_ctrl.HitDirectionController.addHit (Runtime class dictionary)
- last_stand.gui.battle_control.controllers.hit_direction_ctrl.ls_ctrl.HitDirectionController — DECLARES_METHOD → last_stand.gui.battle_control.controllers.hit_direction_ctrl.ls_ctrl.HitDirectionController.artyHitIsPostponed (Runtime class dictionary)
- last_stand.gui.battle_control.controllers.hit_direction_ctrl.ls_ctrl.HitDirectionController — DECLARES_METHOD → last_stand.gui.battle_control.controllers.hit_direction_ctrl.ls_ctrl.HitDirectionController.clearViewComponents (Runtime class dictionary)
- last_stand.gui.battle_control.controllers.hit_direction_ctrl.ls_ctrl.HitDirectionController — DECLARES_METHOD → last_stand.gui.battle_control.controllers.hit_direction_ctrl.ls_ctrl.HitDirectionController.getControllerID (Runtime class dictionary)
- last_stand.gui.battle_control.controllers.hit_direction_ctrl.ls_ctrl.HitDirectionController — DECLARES_METHOD → last_stand.gui.battle_control.controllers.hit_direction_ctrl.ls_ctrl.HitDirectionController.getHit (Runtime class dictionary)
- last_stand.gui.battle_control.controllers.hit_direction_ctrl.ls_ctrl.HitDirectionController — DECLARES_METHOD → last_stand.gui.battle_control.controllers.hit_direction_ctrl.ls_ctrl.HitDirectionController.isVisible (Runtime class dictionary)
- last_stand.gui.battle_control.controllers.hit_direction_ctrl.ls_ctrl.HitDirectionController — DECLARES_METHOD → last_stand.gui.battle_control.controllers.hit_direction_ctrl.ls_ctrl.HitDirectionController.removeArtyHitPrediction (Runtime class dictionary)
- last_stand.gui.battle_control.controllers.hit_direction_ctrl.ls_ctrl.HitDirectionController — DECLARES_METHOD → last_stand.gui.battle_control.controllers.hit_direction_ctrl.ls_ctrl.HitDirectionController.setViewComponents (Runtime class dictionary)
- last_stand.gui.battle_control.controllers.hit_direction_ctrl.ls_ctrl.HitDirectionController — DECLARES_METHOD → last_stand.gui.battle_control.controllers.hit_direction_ctrl.ls_ctrl.HitDirectionController.setVisible (Runtime class dictionary)
- last_stand.gui.battle_control.controllers.hit_direction_ctrl.ls_ctrl.HitDirectionController — DECLARES_METHOD → last_stand.gui.battle_control.controllers.hit_direction_ctrl.ls_ctrl.HitDirectionController.startControl (Runtime class dictionary)
- last_stand.gui.battle_control.controllers.hit_direction_ctrl.ls_ctrl.HitDirectionController — DECLARES_METHOD → last_stand.gui.battle_control.controllers.hit_direction_ctrl.ls_ctrl.HitDirectionController.stopControl (Runtime class dictionary)
- last_stand.gui.battle_control.controllers.hit_direction_ctrl.ls_ctrl.HitDirectionController — INHERITS → gui.battle_control.view_components.IViewComponentsController (Runtime class __bases__)
- last_stand.gui.battle_control.controllers.hit_direction_ctrl.ls_ctrl.HitType — INHERITS → enum.Enum (Runtime class __bases__)
- last_stand.gui.battle_control.controllers.hit_direction_ctrl.ls_ctrl.LSHitDirectionControllerPlayer — DECLARES_METHOD → last_stand.gui.battle_control.controllers.hit_direction_ctrl.ls_ctrl.LSHitDirectionControllerPlayer.stopControl (Runtime class dictionary)
- last_stand.gui.battle_control.controllers.hit_direction_ctrl.ls_ctrl.LSHitDirectionControllerPlayer — INHERITS → last_stand.gui.battle_control.controllers.hit_direction_ctrl.ls_ctrl.LSHitDirectionController (Runtime class __bases__)
- last_stand.gui.battle_control.controllers.hit_direction_ctrl.ls_ctrl.LSHitDirectionController — DECLARES_METHOD → last_stand.gui.battle_control.controllers.hit_direction_ctrl.ls_ctrl.LSHitDirectionController.addHit (Runtime class dictionary)
- last_stand.gui.battle_control.controllers.hit_direction_ctrl.ls_ctrl.LSHitDirectionController — INHERITS → gui.battle_control.controllers.hit_direction_ctrl.ctrl.HitDirectionController (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:59:15Z | runtime_introspection | Read-only REPL inventory: 47 symbols and 44 relationships.
