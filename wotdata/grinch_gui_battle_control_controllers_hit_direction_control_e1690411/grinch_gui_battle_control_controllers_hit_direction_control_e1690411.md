# grinch.gui.battle_control.controllers.hit_direction_control runtime API

- Module: grinch.gui.battle_control.controllers.hit_direction_control
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:04:06Z
- Symbols: 33
- Resources: 0

## Runtime symbols

### grinch.gui.battle_control.controllers.hit_direction_control

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "GrinchHitDamagePull", 
    "GrinchHitDirectionController", 
    "GrinchHitDirectionControllerPlayer", 
    "HitDamagePull", 
    "HitDirectionController", 
    "HitDirectionControllerPlayer", 
    "absolute_import"
  ]
}

### grinch.gui.battle_control.controllers.hit_direction_control.GrinchHitDamagePull

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "_MAX_INDICATORS", 
    "maxIndicators"
  ], 
  "bases": [
    "gui.battle_control.controllers.hit_direction_ctrl.pulls.HitDamagePull"
  ]
}

### grinch.gui.battle_control.controllers.hit_direction_control.GrinchHitDamagePull.maxIndicators

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.battle_control.controllers.hit_direction_control.GrinchHitDamagePull", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "grinch/scripts/client/grinch/gui/battle_control/controllers/hit_direction_control.py", 
    "first_line": 10, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.battle_control.controllers.hit_direction_control.GrinchHitDirectionController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "_DAMAGE_PULL_CLASS"
  ], 
  "bases": [
    "gui.battle_control.controllers.hit_direction_ctrl.ctrl.HitDirectionController"
  ]
}

### grinch.gui.battle_control.controllers.hit_direction_control.GrinchHitDirectionControllerPlayer

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "gui.battle_control.controllers.hit_direction_ctrl.ctrl.HitDirectionControllerPlayer"
  ]
}

### grinch.gui.battle_control.controllers.hit_direction_control.HitDamagePull

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_HitDamagePull__sessionProvider", 
    "_compareHits", 
    "_createPull", 
    "invalidateSettings", 
    "isValidHit", 
    "setIndicator", 
    "settingsCore"
  ], 
  "bases": [
    "gui.battle_control.controllers.hit_direction_ctrl.pulls.BaseHitPull"
  ]
}

### grinch.gui.battle_control.controllers.hit_direction_control.HitDamagePull._compareHits

- Kind: method
- Signature: (self, hitData, newHitData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.battle_control.controllers.hit_direction_control.HitDamagePull", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "hitData", 
      "newHitData"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/hit_direction_ctrl/pulls.py", 
    "first_line": 254, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.battle_control.controllers.hit_direction_control.HitDamagePull._createPull

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.battle_control.controllers.hit_direction_control.HitDamagePull", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/hit_direction_ctrl/pulls.py", 
    "first_line": 289, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.battle_control.controllers.hit_direction_control.HitDamagePull.invalidateSettings

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.battle_control.controllers.hit_direction_control.HitDamagePull", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "diff"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/hit_direction_ctrl/pulls.py", 
    "first_line": 279, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.battle_control.controllers.hit_direction_control.HitDamagePull.isValidHit

- Kind: method
- Signature: (self, hitData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.battle_control.controllers.hit_direction_control.HitDamagePull", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "hitData"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/hit_direction_ctrl/pulls.py", 
    "first_line": 224, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.battle_control.controllers.hit_direction_control.HitDamagePull.setIndicator

- Kind: method
- Signature: (self, indicatorProxy)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.battle_control.controllers.hit_direction_control.HitDamagePull", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "indicatorProxy"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/hit_direction_ctrl/pulls.py", 
    "first_line": 218, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.battle_control.controllers.hit_direction_control.HitDirectionController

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

### grinch.gui.battle_control.controllers.hit_direction_control.HitDirectionController._HitDirectionController__clearHideCallbacks

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.battle_control.controllers.hit_direction_control.HitDirectionController", 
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

### grinch.gui.battle_control.controllers.hit_direction_control.HitDirectionController._HitDirectionController__handleGUIVisibility

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.battle_control.controllers.hit_direction_control.HitDirectionController", 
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

### grinch.gui.battle_control.controllers.hit_direction_control.HitDirectionController._HitDirectionController__isFriendlyFireMode

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.battle_control.controllers.hit_direction_control.HitDirectionController", 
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

### grinch.gui.battle_control.controllers.hit_direction_control.HitDirectionController._HitDirectionController__onPostmortemKillerVision

- Kind: method
- Signature: (self, killerVehicleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.battle_control.controllers.hit_direction_control.HitDirectionController", 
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

### grinch.gui.battle_control.controllers.hit_direction_control.HitDirectionController._HitDirectionController__onSettingsChanged

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.battle_control.controllers.hit_direction_control.HitDirectionController", 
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

### grinch.gui.battle_control.controllers.hit_direction_control.HitDirectionController._HitDirectionController__onVehicleControlling

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.battle_control.controllers.hit_direction_control.HitDirectionController", 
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

### grinch.gui.battle_control.controllers.hit_direction_control.HitDirectionController._hideAllHits

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.battle_control.controllers.hit_direction_control.HitDirectionController", 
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

### grinch.gui.battle_control.controllers.hit_direction_control.HitDirectionController.addArtyHitPrediction

- Kind: method
- Signature: (self, yaw)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.battle_control.controllers.hit_direction_control.HitDirectionController", 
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

### grinch.gui.battle_control.controllers.hit_direction_control.HitDirectionController.addHit

- Kind: method
- Signature: (self, hitDirYaw, attackerID, damage, isBlocked, critFlags, isHighExplosive, damagedID, attackReasonID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.battle_control.controllers.hit_direction_control.HitDirectionController", 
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

### grinch.gui.battle_control.controllers.hit_direction_control.HitDirectionController.artyHitIsPostponed

- Kind: method
- Signature: (self, yaw)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.battle_control.controllers.hit_direction_control.HitDirectionController", 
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

### grinch.gui.battle_control.controllers.hit_direction_control.HitDirectionController.clearViewComponents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.battle_control.controllers.hit_direction_control.HitDirectionController", 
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

### grinch.gui.battle_control.controllers.hit_direction_control.HitDirectionController.getControllerID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.battle_control.controllers.hit_direction_control.HitDirectionController", 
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

### grinch.gui.battle_control.controllers.hit_direction_control.HitDirectionController.getHit

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.battle_control.controllers.hit_direction_control.HitDirectionController", 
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

### grinch.gui.battle_control.controllers.hit_direction_control.HitDirectionController.isVisible

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.battle_control.controllers.hit_direction_control.HitDirectionController", 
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

### grinch.gui.battle_control.controllers.hit_direction_control.HitDirectionController.removeArtyHitPrediction

- Kind: method
- Signature: (self, yaw)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.battle_control.controllers.hit_direction_control.HitDirectionController", 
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

### grinch.gui.battle_control.controllers.hit_direction_control.HitDirectionController.setViewComponents

- Kind: method
- Signature: (self, *components)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.battle_control.controllers.hit_direction_control.HitDirectionController", 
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

### grinch.gui.battle_control.controllers.hit_direction_control.HitDirectionController.setVisible

- Kind: method
- Signature: (self, flag)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.battle_control.controllers.hit_direction_control.HitDirectionController", 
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

### grinch.gui.battle_control.controllers.hit_direction_control.HitDirectionController.startControl

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.battle_control.controllers.hit_direction_control.HitDirectionController", 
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

### grinch.gui.battle_control.controllers.hit_direction_control.HitDirectionController.stopControl

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.battle_control.controllers.hit_direction_control.HitDirectionController", 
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

### grinch.gui.battle_control.controllers.hit_direction_control.HitDirectionControllerPlayer

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "stopControl"
  ], 
  "bases": [
    "gui.battle_control.controllers.hit_direction_ctrl.ctrl.HitDirectionController"
  ]
}

### grinch.gui.battle_control.controllers.hit_direction_control.HitDirectionControllerPlayer.stopControl

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.battle_control.controllers.hit_direction_control.HitDirectionControllerPlayer", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/hit_direction_ctrl/ctrl.py", 
    "first_line": 215, 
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

- grinch.gui.battle_control.controllers.hit_direction_control.GrinchHitDamagePull — DECLARES_METHOD → grinch.gui.battle_control.controllers.hit_direction_control.GrinchHitDamagePull.maxIndicators (Runtime class dictionary)
- grinch.gui.battle_control.controllers.hit_direction_control.GrinchHitDamagePull — INHERITS → gui.battle_control.controllers.hit_direction_ctrl.pulls.HitDamagePull (Runtime class __bases__)
- grinch.gui.battle_control.controllers.hit_direction_control.GrinchHitDirectionControllerPlayer — INHERITS → gui.battle_control.controllers.hit_direction_ctrl.ctrl.HitDirectionControllerPlayer (Runtime class __bases__)
- grinch.gui.battle_control.controllers.hit_direction_control.GrinchHitDirectionController — INHERITS → gui.battle_control.controllers.hit_direction_ctrl.ctrl.HitDirectionController (Runtime class __bases__)
- grinch.gui.battle_control.controllers.hit_direction_control.HitDamagePull — DECLARES_METHOD → grinch.gui.battle_control.controllers.hit_direction_control.HitDamagePull._compareHits (Runtime class dictionary)
- grinch.gui.battle_control.controllers.hit_direction_control.HitDamagePull — DECLARES_METHOD → grinch.gui.battle_control.controllers.hit_direction_control.HitDamagePull._createPull (Runtime class dictionary)
- grinch.gui.battle_control.controllers.hit_direction_control.HitDamagePull — DECLARES_METHOD → grinch.gui.battle_control.controllers.hit_direction_control.HitDamagePull.invalidateSettings (Runtime class dictionary)
- grinch.gui.battle_control.controllers.hit_direction_control.HitDamagePull — DECLARES_METHOD → grinch.gui.battle_control.controllers.hit_direction_control.HitDamagePull.isValidHit (Runtime class dictionary)
- grinch.gui.battle_control.controllers.hit_direction_control.HitDamagePull — DECLARES_METHOD → grinch.gui.battle_control.controllers.hit_direction_control.HitDamagePull.setIndicator (Runtime class dictionary)
- grinch.gui.battle_control.controllers.hit_direction_control.HitDamagePull — INHERITS → gui.battle_control.controllers.hit_direction_ctrl.pulls.BaseHitPull (Runtime class __bases__)
- grinch.gui.battle_control.controllers.hit_direction_control.HitDirectionControllerPlayer — DECLARES_METHOD → grinch.gui.battle_control.controllers.hit_direction_control.HitDirectionControllerPlayer.stopControl (Runtime class dictionary)
- grinch.gui.battle_control.controllers.hit_direction_control.HitDirectionControllerPlayer — INHERITS → gui.battle_control.controllers.hit_direction_ctrl.ctrl.HitDirectionController (Runtime class __bases__)
- grinch.gui.battle_control.controllers.hit_direction_control.HitDirectionController — DECLARES_METHOD → grinch.gui.battle_control.controllers.hit_direction_control.HitDirectionController._HitDirectionController__clearHideCallbacks (Runtime class dictionary)
- grinch.gui.battle_control.controllers.hit_direction_control.HitDirectionController — DECLARES_METHOD → grinch.gui.battle_control.controllers.hit_direction_control.HitDirectionController._HitDirectionController__handleGUIVisibility (Runtime class dictionary)
- grinch.gui.battle_control.controllers.hit_direction_control.HitDirectionController — DECLARES_METHOD → grinch.gui.battle_control.controllers.hit_direction_control.HitDirectionController._HitDirectionController__isFriendlyFireMode (Runtime class dictionary)
- grinch.gui.battle_control.controllers.hit_direction_control.HitDirectionController — DECLARES_METHOD → grinch.gui.battle_control.controllers.hit_direction_control.HitDirectionController._HitDirectionController__onPostmortemKillerVision (Runtime class dictionary)
- grinch.gui.battle_control.controllers.hit_direction_control.HitDirectionController — DECLARES_METHOD → grinch.gui.battle_control.controllers.hit_direction_control.HitDirectionController._HitDirectionController__onSettingsChanged (Runtime class dictionary)
- grinch.gui.battle_control.controllers.hit_direction_control.HitDirectionController — DECLARES_METHOD → grinch.gui.battle_control.controllers.hit_direction_control.HitDirectionController._HitDirectionController__onVehicleControlling (Runtime class dictionary)
- grinch.gui.battle_control.controllers.hit_direction_control.HitDirectionController — DECLARES_METHOD → grinch.gui.battle_control.controllers.hit_direction_control.HitDirectionController._hideAllHits (Runtime class dictionary)
- grinch.gui.battle_control.controllers.hit_direction_control.HitDirectionController — DECLARES_METHOD → grinch.gui.battle_control.controllers.hit_direction_control.HitDirectionController.addArtyHitPrediction (Runtime class dictionary)
- grinch.gui.battle_control.controllers.hit_direction_control.HitDirectionController — DECLARES_METHOD → grinch.gui.battle_control.controllers.hit_direction_control.HitDirectionController.addHit (Runtime class dictionary)
- grinch.gui.battle_control.controllers.hit_direction_control.HitDirectionController — DECLARES_METHOD → grinch.gui.battle_control.controllers.hit_direction_control.HitDirectionController.artyHitIsPostponed (Runtime class dictionary)
- grinch.gui.battle_control.controllers.hit_direction_control.HitDirectionController — DECLARES_METHOD → grinch.gui.battle_control.controllers.hit_direction_control.HitDirectionController.clearViewComponents (Runtime class dictionary)
- grinch.gui.battle_control.controllers.hit_direction_control.HitDirectionController — DECLARES_METHOD → grinch.gui.battle_control.controllers.hit_direction_control.HitDirectionController.getControllerID (Runtime class dictionary)
- grinch.gui.battle_control.controllers.hit_direction_control.HitDirectionController — DECLARES_METHOD → grinch.gui.battle_control.controllers.hit_direction_control.HitDirectionController.getHit (Runtime class dictionary)
- grinch.gui.battle_control.controllers.hit_direction_control.HitDirectionController — DECLARES_METHOD → grinch.gui.battle_control.controllers.hit_direction_control.HitDirectionController.isVisible (Runtime class dictionary)
- grinch.gui.battle_control.controllers.hit_direction_control.HitDirectionController — DECLARES_METHOD → grinch.gui.battle_control.controllers.hit_direction_control.HitDirectionController.removeArtyHitPrediction (Runtime class dictionary)
- grinch.gui.battle_control.controllers.hit_direction_control.HitDirectionController — DECLARES_METHOD → grinch.gui.battle_control.controllers.hit_direction_control.HitDirectionController.setViewComponents (Runtime class dictionary)
- grinch.gui.battle_control.controllers.hit_direction_control.HitDirectionController — DECLARES_METHOD → grinch.gui.battle_control.controllers.hit_direction_control.HitDirectionController.setVisible (Runtime class dictionary)
- grinch.gui.battle_control.controllers.hit_direction_control.HitDirectionController — DECLARES_METHOD → grinch.gui.battle_control.controllers.hit_direction_control.HitDirectionController.startControl (Runtime class dictionary)
- grinch.gui.battle_control.controllers.hit_direction_control.HitDirectionController — DECLARES_METHOD → grinch.gui.battle_control.controllers.hit_direction_control.HitDirectionController.stopControl (Runtime class dictionary)
- grinch.gui.battle_control.controllers.hit_direction_control.HitDirectionController — INHERITS → gui.battle_control.view_components.IViewComponentsController (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:04:06Z | runtime_introspection | Read-only REPL inventory: 33 symbols and 32 relationships.
