# grinch.gui.battle_control.controllers.hit_direction_control runtime API

- Module: grinch.gui.battle_control.controllers.hit_direction_control
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:18:31Z
- Symbols: 33
- Resources: 0

## Runtime symbols

### grinch.gui.battle_control.controllers.hit_direction_control

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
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
  "attribute_count": 4, 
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
  "owner_class": "grinch.gui.battle_control.controllers.hit_direction_control.GrinchHitDamagePull"
}

### grinch.gui.battle_control.controllers.hit_direction_control.GrinchHitDirectionController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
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
  "attribute_count": 2, 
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
  "attribute_count": 12, 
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
  "owner_class": "grinch.gui.battle_control.controllers.hit_direction_control.HitDamagePull"
}

### grinch.gui.battle_control.controllers.hit_direction_control.HitDamagePull._createPull

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.battle_control.controllers.hit_direction_control.HitDamagePull"
}

### grinch.gui.battle_control.controllers.hit_direction_control.HitDamagePull.invalidateSettings

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.battle_control.controllers.hit_direction_control.HitDamagePull"
}

### grinch.gui.battle_control.controllers.hit_direction_control.HitDamagePull.isValidHit

- Kind: method
- Signature: (self, hitData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.battle_control.controllers.hit_direction_control.HitDamagePull"
}

### grinch.gui.battle_control.controllers.hit_direction_control.HitDamagePull.setIndicator

- Kind: method
- Signature: (self, indicatorProxy)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.battle_control.controllers.hit_direction_control.HitDamagePull"
}

### grinch.gui.battle_control.controllers.hit_direction_control.HitDirectionController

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

### grinch.gui.battle_control.controllers.hit_direction_control.HitDirectionController._HitDirectionController__clearHideCallbacks

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.battle_control.controllers.hit_direction_control.HitDirectionController"
}

### grinch.gui.battle_control.controllers.hit_direction_control.HitDirectionController._HitDirectionController__handleGUIVisibility

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.battle_control.controllers.hit_direction_control.HitDirectionController"
}

### grinch.gui.battle_control.controllers.hit_direction_control.HitDirectionController._HitDirectionController__isFriendlyFireMode

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.battle_control.controllers.hit_direction_control.HitDirectionController"
}

### grinch.gui.battle_control.controllers.hit_direction_control.HitDirectionController._HitDirectionController__onPostmortemKillerVision

- Kind: method
- Signature: (self, killerVehicleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.battle_control.controllers.hit_direction_control.HitDirectionController"
}

### grinch.gui.battle_control.controllers.hit_direction_control.HitDirectionController._HitDirectionController__onSettingsChanged

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.battle_control.controllers.hit_direction_control.HitDirectionController"
}

### grinch.gui.battle_control.controllers.hit_direction_control.HitDirectionController._HitDirectionController__onVehicleControlling

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.battle_control.controllers.hit_direction_control.HitDirectionController"
}

### grinch.gui.battle_control.controllers.hit_direction_control.HitDirectionController._hideAllHits

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.battle_control.controllers.hit_direction_control.HitDirectionController"
}

### grinch.gui.battle_control.controllers.hit_direction_control.HitDirectionController.addArtyHitPrediction

- Kind: method
- Signature: (self, yaw)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.battle_control.controllers.hit_direction_control.HitDirectionController"
}

### grinch.gui.battle_control.controllers.hit_direction_control.HitDirectionController.addHit

- Kind: method
- Signature: (self, hitDirYaw, attackerID, damage, isBlocked, critFlags, isHighExplosive, damagedID, attackReasonID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.battle_control.controllers.hit_direction_control.HitDirectionController"
}

### grinch.gui.battle_control.controllers.hit_direction_control.HitDirectionController.artyHitIsPostponed

- Kind: method
- Signature: (self, yaw)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.battle_control.controllers.hit_direction_control.HitDirectionController"
}

### grinch.gui.battle_control.controllers.hit_direction_control.HitDirectionController.clearViewComponents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.battle_control.controllers.hit_direction_control.HitDirectionController"
}

### grinch.gui.battle_control.controllers.hit_direction_control.HitDirectionController.getControllerID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.battle_control.controllers.hit_direction_control.HitDirectionController"
}

### grinch.gui.battle_control.controllers.hit_direction_control.HitDirectionController.getHit

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.battle_control.controllers.hit_direction_control.HitDirectionController"
}

### grinch.gui.battle_control.controllers.hit_direction_control.HitDirectionController.isVisible

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.battle_control.controllers.hit_direction_control.HitDirectionController"
}

### grinch.gui.battle_control.controllers.hit_direction_control.HitDirectionController.removeArtyHitPrediction

- Kind: method
- Signature: (self, yaw)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.battle_control.controllers.hit_direction_control.HitDirectionController"
}

### grinch.gui.battle_control.controllers.hit_direction_control.HitDirectionController.setViewComponents

- Kind: method
- Signature: (self, *components)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.battle_control.controllers.hit_direction_control.HitDirectionController"
}

### grinch.gui.battle_control.controllers.hit_direction_control.HitDirectionController.setVisible

- Kind: method
- Signature: (self, flag)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.battle_control.controllers.hit_direction_control.HitDirectionController"
}

### grinch.gui.battle_control.controllers.hit_direction_control.HitDirectionController.startControl

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.battle_control.controllers.hit_direction_control.HitDirectionController"
}

### grinch.gui.battle_control.controllers.hit_direction_control.HitDirectionController.stopControl

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.battle_control.controllers.hit_direction_control.HitDirectionController"
}

### grinch.gui.battle_control.controllers.hit_direction_control.HitDirectionControllerPlayer

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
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
  "owner_class": "grinch.gui.battle_control.controllers.hit_direction_control.HitDirectionControllerPlayer"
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

- 2026-12-12T22:41:56Z | runtime_introspection | Read-only REPL inventory: 33 symbols and 32 relationships.
