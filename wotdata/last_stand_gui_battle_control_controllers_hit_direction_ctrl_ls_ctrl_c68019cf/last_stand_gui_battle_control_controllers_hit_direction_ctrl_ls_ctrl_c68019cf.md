# last_stand.gui.battle_control.controllers.hit_direction_ctrl.ls_ctrl runtime API

- Module: last_stand.gui.battle_control.controllers.hit_direction_ctrl.ls_ctrl
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:32:58Z
- Symbols: 47
- Resources: 0

## Runtime symbols

### last_stand.gui.battle_control.controllers.hit_direction_ctrl.ls_ctrl

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 14, 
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
  "attribute_count": 32, 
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
  "owner_class": "last_stand.gui.battle_control.controllers.hit_direction_ctrl.ls_ctrl.HitData"
}

### last_stand.gui.battle_control.controllers.hit_direction_ctrl.ls_ctrl.HitData.extend

- Kind: method
- Signature: (self, hitData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.battle_control.controllers.hit_direction_ctrl.ls_ctrl.HitData"
}

### last_stand.gui.battle_control.controllers.hit_direction_ctrl.ls_ctrl.HitData.getAttackerVehicleClassTag

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.battle_control.controllers.hit_direction_ctrl.ls_ctrl.HitData"
}

### last_stand.gui.battle_control.controllers.hit_direction_ctrl.ls_ctrl.HitData.getAttackerVehicleName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.battle_control.controllers.hit_direction_ctrl.ls_ctrl.HitData"
}

### last_stand.gui.battle_control.controllers.hit_direction_ctrl.ls_ctrl.HitData.getCriticalFlags

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.battle_control.controllers.hit_direction_ctrl.ls_ctrl.HitData"
}

### last_stand.gui.battle_control.controllers.hit_direction_ctrl.ls_ctrl.HitData.getCritsCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.battle_control.controllers.hit_direction_ctrl.ls_ctrl.HitData"
}

### last_stand.gui.battle_control.controllers.hit_direction_ctrl.ls_ctrl.HitData.getDamage

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.battle_control.controllers.hit_direction_ctrl.ls_ctrl.HitData"
}

### last_stand.gui.battle_control.controllers.hit_direction_ctrl.ls_ctrl.HitData.getHitFlags

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.battle_control.controllers.hit_direction_ctrl.ls_ctrl.HitData"
}

### last_stand.gui.battle_control.controllers.hit_direction_ctrl.ls_ctrl.HitData.getPlayerVehicleMaxHP

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.battle_control.controllers.hit_direction_ctrl.ls_ctrl.HitData"
}

### last_stand.gui.battle_control.controllers.hit_direction_ctrl.ls_ctrl.HitData.isAttackerAlly

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.battle_control.controllers.hit_direction_ctrl.ls_ctrl.HitData"
}

### last_stand.gui.battle_control.controllers.hit_direction_ctrl.ls_ctrl.HitData.isBattleAbilityConsumable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.battle_control.controllers.hit_direction_ctrl.ls_ctrl.HitData"
}

### last_stand.gui.battle_control.controllers.hit_direction_ctrl.ls_ctrl.HitData.isBattleConsumables

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.battle_control.controllers.hit_direction_ctrl.ls_ctrl.HitData"
}

### last_stand.gui.battle_control.controllers.hit_direction_ctrl.ls_ctrl.HitData.isBlocked

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.battle_control.controllers.hit_direction_ctrl.ls_ctrl.HitData"
}

### last_stand.gui.battle_control.controllers.hit_direction_ctrl.ls_ctrl.HitData.isCritical

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.battle_control.controllers.hit_direction_ctrl.ls_ctrl.HitData"
}

### last_stand.gui.battle_control.controllers.hit_direction_ctrl.ls_ctrl.HitData.isDamage

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.battle_control.controllers.hit_direction_ctrl.ls_ctrl.HitData"
}

### last_stand.gui.battle_control.controllers.hit_direction_ctrl.ls_ctrl.HitData.isFriendlyFire

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.battle_control.controllers.hit_direction_ctrl.ls_ctrl.HitData"
}

### last_stand.gui.battle_control.controllers.hit_direction_ctrl.ls_ctrl.HitData.isHighExplosive

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.battle_control.controllers.hit_direction_ctrl.ls_ctrl.HitData"
}

### last_stand.gui.battle_control.controllers.hit_direction_ctrl.ls_ctrl.HitData.isNonPlayerAttackReason

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.battle_control.controllers.hit_direction_ctrl.ls_ctrl.HitData"
}

### last_stand.gui.battle_control.controllers.hit_direction_ctrl.ls_ctrl.HitDirectionController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 35, 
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
  "owner_class": "last_stand.gui.battle_control.controllers.hit_direction_ctrl.ls_ctrl.HitDirectionController"
}

### last_stand.gui.battle_control.controllers.hit_direction_ctrl.ls_ctrl.HitDirectionController._HitDirectionController__handleGUIVisibility

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.battle_control.controllers.hit_direction_ctrl.ls_ctrl.HitDirectionController"
}

### last_stand.gui.battle_control.controllers.hit_direction_ctrl.ls_ctrl.HitDirectionController._HitDirectionController__isFriendlyFireMode

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.battle_control.controllers.hit_direction_ctrl.ls_ctrl.HitDirectionController"
}

### last_stand.gui.battle_control.controllers.hit_direction_ctrl.ls_ctrl.HitDirectionController._HitDirectionController__onPostmortemKillerVision

- Kind: method
- Signature: (self, killerVehicleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.battle_control.controllers.hit_direction_ctrl.ls_ctrl.HitDirectionController"
}

### last_stand.gui.battle_control.controllers.hit_direction_ctrl.ls_ctrl.HitDirectionController._HitDirectionController__onSettingsChanged

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.battle_control.controllers.hit_direction_ctrl.ls_ctrl.HitDirectionController"
}

### last_stand.gui.battle_control.controllers.hit_direction_ctrl.ls_ctrl.HitDirectionController._HitDirectionController__onVehicleControlling

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.battle_control.controllers.hit_direction_ctrl.ls_ctrl.HitDirectionController"
}

### last_stand.gui.battle_control.controllers.hit_direction_ctrl.ls_ctrl.HitDirectionController._hideAllHits

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.battle_control.controllers.hit_direction_ctrl.ls_ctrl.HitDirectionController"
}

### last_stand.gui.battle_control.controllers.hit_direction_ctrl.ls_ctrl.HitDirectionController.addArtyHitPrediction

- Kind: method
- Signature: (self, yaw)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.battle_control.controllers.hit_direction_ctrl.ls_ctrl.HitDirectionController"
}

### last_stand.gui.battle_control.controllers.hit_direction_ctrl.ls_ctrl.HitDirectionController.addHit

- Kind: method
- Signature: (self, hitDirYaw, attackerID, damage, isBlocked, critFlags, isHighExplosive, damagedID, attackReasonID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.battle_control.controllers.hit_direction_ctrl.ls_ctrl.HitDirectionController"
}

### last_stand.gui.battle_control.controllers.hit_direction_ctrl.ls_ctrl.HitDirectionController.artyHitIsPostponed

- Kind: method
- Signature: (self, yaw)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.battle_control.controllers.hit_direction_ctrl.ls_ctrl.HitDirectionController"
}

### last_stand.gui.battle_control.controllers.hit_direction_ctrl.ls_ctrl.HitDirectionController.clearViewComponents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.battle_control.controllers.hit_direction_ctrl.ls_ctrl.HitDirectionController"
}

### last_stand.gui.battle_control.controllers.hit_direction_ctrl.ls_ctrl.HitDirectionController.getControllerID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.battle_control.controllers.hit_direction_ctrl.ls_ctrl.HitDirectionController"
}

### last_stand.gui.battle_control.controllers.hit_direction_ctrl.ls_ctrl.HitDirectionController.getHit

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.battle_control.controllers.hit_direction_ctrl.ls_ctrl.HitDirectionController"
}

### last_stand.gui.battle_control.controllers.hit_direction_ctrl.ls_ctrl.HitDirectionController.isVisible

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.battle_control.controllers.hit_direction_ctrl.ls_ctrl.HitDirectionController"
}

### last_stand.gui.battle_control.controllers.hit_direction_ctrl.ls_ctrl.HitDirectionController.removeArtyHitPrediction

- Kind: method
- Signature: (self, yaw)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.battle_control.controllers.hit_direction_ctrl.ls_ctrl.HitDirectionController"
}

### last_stand.gui.battle_control.controllers.hit_direction_ctrl.ls_ctrl.HitDirectionController.setViewComponents

- Kind: method
- Signature: (self, *components)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.battle_control.controllers.hit_direction_ctrl.ls_ctrl.HitDirectionController"
}

### last_stand.gui.battle_control.controllers.hit_direction_ctrl.ls_ctrl.HitDirectionController.setVisible

- Kind: method
- Signature: (self, flag)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.battle_control.controllers.hit_direction_ctrl.ls_ctrl.HitDirectionController"
}

### last_stand.gui.battle_control.controllers.hit_direction_ctrl.ls_ctrl.HitDirectionController.startControl

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.battle_control.controllers.hit_direction_ctrl.ls_ctrl.HitDirectionController"
}

### last_stand.gui.battle_control.controllers.hit_direction_ctrl.ls_ctrl.HitDirectionController.stopControl

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.battle_control.controllers.hit_direction_ctrl.ls_ctrl.HitDirectionController"
}

### last_stand.gui.battle_control.controllers.hit_direction_ctrl.ls_ctrl.HitType

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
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
  "attribute_count": 4, 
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
  "owner_class": "last_stand.gui.battle_control.controllers.hit_direction_ctrl.ls_ctrl.LSHitDirectionController"
}

### last_stand.gui.battle_control.controllers.hit_direction_ctrl.ls_ctrl.LSHitDirectionControllerPlayer

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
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
  "owner_class": "last_stand.gui.battle_control.controllers.hit_direction_ctrl.ls_ctrl.LSHitDirectionControllerPlayer"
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
  "callable": true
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

- 2026-12-13T12:32:58Z | runtime_introspection | Read-only REPL inventory: 47 symbols and 44 relationships.
