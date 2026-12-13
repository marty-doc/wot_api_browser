# gui.battle_control.controllers.hit_direction_ctrl runtime API

- Module: gui.battle_control.controllers.hit_direction_ctrl
- Status: runtime_inspected
- Last researched (UTC): 2026-12-12T22:43:07Z
- Symbols: 35
- Resources: 0

## Runtime symbols

### gui.battle_control.controllers.hit_direction_ctrl

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 20, 
  "attribute_names": [
    "HitDirectionController", 
    "HitDirectionControllerPlayer", 
    "HitType", 
    "IHitIndicator", 
    "absolute_import", 
    "base", 
    "collectHitDirectionController", 
    "components", 
    "createHitDirectionController", 
    "ctrl", 
    "hit_data", 
    "pulls"
  ]
}

### gui.battle_control.controllers.hit_direction_ctrl.HitDirectionController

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

### gui.battle_control.controllers.hit_direction_ctrl.HitDirectionController._HitDirectionController__clearHideCallbacks

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.hit_direction_ctrl.HitDirectionController"
}

### gui.battle_control.controllers.hit_direction_ctrl.HitDirectionController._HitDirectionController__handleGUIVisibility

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.hit_direction_ctrl.HitDirectionController"
}

### gui.battle_control.controllers.hit_direction_ctrl.HitDirectionController._HitDirectionController__isFriendlyFireMode

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.hit_direction_ctrl.HitDirectionController"
}

### gui.battle_control.controllers.hit_direction_ctrl.HitDirectionController._HitDirectionController__onPostmortemKillerVision

- Kind: method
- Signature: (self, killerVehicleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.hit_direction_ctrl.HitDirectionController"
}

### gui.battle_control.controllers.hit_direction_ctrl.HitDirectionController._HitDirectionController__onSettingsChanged

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.hit_direction_ctrl.HitDirectionController"
}

### gui.battle_control.controllers.hit_direction_ctrl.HitDirectionController._HitDirectionController__onVehicleControlling

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.hit_direction_ctrl.HitDirectionController"
}

### gui.battle_control.controllers.hit_direction_ctrl.HitDirectionController._hideAllHits

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.hit_direction_ctrl.HitDirectionController"
}

### gui.battle_control.controllers.hit_direction_ctrl.HitDirectionController.addArtyHitPrediction

- Kind: method
- Signature: (self, yaw)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.hit_direction_ctrl.HitDirectionController"
}

### gui.battle_control.controllers.hit_direction_ctrl.HitDirectionController.addHit

- Kind: method
- Signature: (self, hitDirYaw, attackerID, damage, isBlocked, critFlags, isHighExplosive, damagedID, attackReasonID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.hit_direction_ctrl.HitDirectionController"
}

### gui.battle_control.controllers.hit_direction_ctrl.HitDirectionController.artyHitIsPostponed

- Kind: method
- Signature: (self, yaw)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.hit_direction_ctrl.HitDirectionController"
}

### gui.battle_control.controllers.hit_direction_ctrl.HitDirectionController.clearViewComponents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.hit_direction_ctrl.HitDirectionController"
}

### gui.battle_control.controllers.hit_direction_ctrl.HitDirectionController.getControllerID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.hit_direction_ctrl.HitDirectionController"
}

### gui.battle_control.controllers.hit_direction_ctrl.HitDirectionController.getHit

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.hit_direction_ctrl.HitDirectionController"
}

### gui.battle_control.controllers.hit_direction_ctrl.HitDirectionController.isVisible

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.hit_direction_ctrl.HitDirectionController"
}

### gui.battle_control.controllers.hit_direction_ctrl.HitDirectionController.removeArtyHitPrediction

- Kind: method
- Signature: (self, yaw)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.hit_direction_ctrl.HitDirectionController"
}

### gui.battle_control.controllers.hit_direction_ctrl.HitDirectionController.setViewComponents

- Kind: method
- Signature: (self, *components)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.hit_direction_ctrl.HitDirectionController"
}

### gui.battle_control.controllers.hit_direction_ctrl.HitDirectionController.setVisible

- Kind: method
- Signature: (self, flag)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.hit_direction_ctrl.HitDirectionController"
}

### gui.battle_control.controllers.hit_direction_ctrl.HitDirectionController.startControl

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.hit_direction_ctrl.HitDirectionController"
}

### gui.battle_control.controllers.hit_direction_ctrl.HitDirectionController.stopControl

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.hit_direction_ctrl.HitDirectionController"
}

### gui.battle_control.controllers.hit_direction_ctrl.HitDirectionControllerPlayer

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

### gui.battle_control.controllers.hit_direction_ctrl.HitDirectionControllerPlayer.stopControl

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.hit_direction_ctrl.HitDirectionControllerPlayer"
}

### gui.battle_control.controllers.hit_direction_ctrl.HitType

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

### gui.battle_control.controllers.hit_direction_ctrl.IHitIndicator

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "destroy", 
    "getBeginAnimationDuration", 
    "getDuration", 
    "getHitType", 
    "hideHitDirection", 
    "invalidateSettings", 
    "setVisible", 
    "showHitDirection"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.battle_control.controllers.hit_direction_ctrl.IHitIndicator.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.hit_direction_ctrl.IHitIndicator"
}

### gui.battle_control.controllers.hit_direction_ctrl.IHitIndicator.getBeginAnimationDuration

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.hit_direction_ctrl.IHitIndicator"
}

### gui.battle_control.controllers.hit_direction_ctrl.IHitIndicator.getDuration

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.hit_direction_ctrl.IHitIndicator"
}

### gui.battle_control.controllers.hit_direction_ctrl.IHitIndicator.getHitType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.hit_direction_ctrl.IHitIndicator"
}

### gui.battle_control.controllers.hit_direction_ctrl.IHitIndicator.hideHitDirection

- Kind: method
- Signature: (self, idx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.hit_direction_ctrl.IHitIndicator"
}

### gui.battle_control.controllers.hit_direction_ctrl.IHitIndicator.invalidateSettings

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.hit_direction_ctrl.IHitIndicator"
}

### gui.battle_control.controllers.hit_direction_ctrl.IHitIndicator.setVisible

- Kind: method
- Signature: (self, flag)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.hit_direction_ctrl.IHitIndicator"
}

### gui.battle_control.controllers.hit_direction_ctrl.IHitIndicator.showHitDirection

- Kind: method
- Signature: (self, idx, hitData, timeLeft)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.hit_direction_ctrl.IHitIndicator"
}

### gui.battle_control.controllers.hit_direction_ctrl.collectHitDirectionController

- Kind: function
- Signature: (guiType, defaultHitDirectionType, defaultHitDirectionPlayerType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.battle_control.controllers.hit_direction_ctrl.createHitDirectionController

- Kind: function
- Signature: (setup)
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

- gui.battle_control.controllers.hit_direction_ctrl.HitDirectionControllerPlayer — DECLARES_METHOD → gui.battle_control.controllers.hit_direction_ctrl.HitDirectionControllerPlayer.stopControl (Runtime class dictionary)
- gui.battle_control.controllers.hit_direction_ctrl.HitDirectionControllerPlayer — INHERITS → gui.battle_control.controllers.hit_direction_ctrl.ctrl.HitDirectionController (Runtime class __bases__)
- gui.battle_control.controllers.hit_direction_ctrl.HitDirectionController — DECLARES_METHOD → gui.battle_control.controllers.hit_direction_ctrl.HitDirectionController._HitDirectionController__clearHideCallbacks (Runtime class dictionary)
- gui.battle_control.controllers.hit_direction_ctrl.HitDirectionController — DECLARES_METHOD → gui.battle_control.controllers.hit_direction_ctrl.HitDirectionController._HitDirectionController__handleGUIVisibility (Runtime class dictionary)
- gui.battle_control.controllers.hit_direction_ctrl.HitDirectionController — DECLARES_METHOD → gui.battle_control.controllers.hit_direction_ctrl.HitDirectionController._HitDirectionController__isFriendlyFireMode (Runtime class dictionary)
- gui.battle_control.controllers.hit_direction_ctrl.HitDirectionController — DECLARES_METHOD → gui.battle_control.controllers.hit_direction_ctrl.HitDirectionController._HitDirectionController__onPostmortemKillerVision (Runtime class dictionary)
- gui.battle_control.controllers.hit_direction_ctrl.HitDirectionController — DECLARES_METHOD → gui.battle_control.controllers.hit_direction_ctrl.HitDirectionController._HitDirectionController__onSettingsChanged (Runtime class dictionary)
- gui.battle_control.controllers.hit_direction_ctrl.HitDirectionController — DECLARES_METHOD → gui.battle_control.controllers.hit_direction_ctrl.HitDirectionController._HitDirectionController__onVehicleControlling (Runtime class dictionary)
- gui.battle_control.controllers.hit_direction_ctrl.HitDirectionController — DECLARES_METHOD → gui.battle_control.controllers.hit_direction_ctrl.HitDirectionController._hideAllHits (Runtime class dictionary)
- gui.battle_control.controllers.hit_direction_ctrl.HitDirectionController — DECLARES_METHOD → gui.battle_control.controllers.hit_direction_ctrl.HitDirectionController.addArtyHitPrediction (Runtime class dictionary)
- gui.battle_control.controllers.hit_direction_ctrl.HitDirectionController — DECLARES_METHOD → gui.battle_control.controllers.hit_direction_ctrl.HitDirectionController.addHit (Runtime class dictionary)
- gui.battle_control.controllers.hit_direction_ctrl.HitDirectionController — DECLARES_METHOD → gui.battle_control.controllers.hit_direction_ctrl.HitDirectionController.artyHitIsPostponed (Runtime class dictionary)
- gui.battle_control.controllers.hit_direction_ctrl.HitDirectionController — DECLARES_METHOD → gui.battle_control.controllers.hit_direction_ctrl.HitDirectionController.clearViewComponents (Runtime class dictionary)
- gui.battle_control.controllers.hit_direction_ctrl.HitDirectionController — DECLARES_METHOD → gui.battle_control.controllers.hit_direction_ctrl.HitDirectionController.getControllerID (Runtime class dictionary)
- gui.battle_control.controllers.hit_direction_ctrl.HitDirectionController — DECLARES_METHOD → gui.battle_control.controllers.hit_direction_ctrl.HitDirectionController.getHit (Runtime class dictionary)
- gui.battle_control.controllers.hit_direction_ctrl.HitDirectionController — DECLARES_METHOD → gui.battle_control.controllers.hit_direction_ctrl.HitDirectionController.isVisible (Runtime class dictionary)
- gui.battle_control.controllers.hit_direction_ctrl.HitDirectionController — DECLARES_METHOD → gui.battle_control.controllers.hit_direction_ctrl.HitDirectionController.removeArtyHitPrediction (Runtime class dictionary)
- gui.battle_control.controllers.hit_direction_ctrl.HitDirectionController — DECLARES_METHOD → gui.battle_control.controllers.hit_direction_ctrl.HitDirectionController.setViewComponents (Runtime class dictionary)
- gui.battle_control.controllers.hit_direction_ctrl.HitDirectionController — DECLARES_METHOD → gui.battle_control.controllers.hit_direction_ctrl.HitDirectionController.setVisible (Runtime class dictionary)
- gui.battle_control.controllers.hit_direction_ctrl.HitDirectionController — DECLARES_METHOD → gui.battle_control.controllers.hit_direction_ctrl.HitDirectionController.startControl (Runtime class dictionary)
- gui.battle_control.controllers.hit_direction_ctrl.HitDirectionController — DECLARES_METHOD → gui.battle_control.controllers.hit_direction_ctrl.HitDirectionController.stopControl (Runtime class dictionary)
- gui.battle_control.controllers.hit_direction_ctrl.HitDirectionController — INHERITS → gui.battle_control.view_components.IViewComponentsController (Runtime class __bases__)
- gui.battle_control.controllers.hit_direction_ctrl.HitType — INHERITS → enum.Enum (Runtime class __bases__)
- gui.battle_control.controllers.hit_direction_ctrl.IHitIndicator — DECLARES_METHOD → gui.battle_control.controllers.hit_direction_ctrl.IHitIndicator.destroy (Runtime class dictionary)
- gui.battle_control.controllers.hit_direction_ctrl.IHitIndicator — DECLARES_METHOD → gui.battle_control.controllers.hit_direction_ctrl.IHitIndicator.getBeginAnimationDuration (Runtime class dictionary)
- gui.battle_control.controllers.hit_direction_ctrl.IHitIndicator — DECLARES_METHOD → gui.battle_control.controllers.hit_direction_ctrl.IHitIndicator.getDuration (Runtime class dictionary)
- gui.battle_control.controllers.hit_direction_ctrl.IHitIndicator — DECLARES_METHOD → gui.battle_control.controllers.hit_direction_ctrl.IHitIndicator.getHitType (Runtime class dictionary)
- gui.battle_control.controllers.hit_direction_ctrl.IHitIndicator — DECLARES_METHOD → gui.battle_control.controllers.hit_direction_ctrl.IHitIndicator.hideHitDirection (Runtime class dictionary)
- gui.battle_control.controllers.hit_direction_ctrl.IHitIndicator — DECLARES_METHOD → gui.battle_control.controllers.hit_direction_ctrl.IHitIndicator.invalidateSettings (Runtime class dictionary)
- gui.battle_control.controllers.hit_direction_ctrl.IHitIndicator — DECLARES_METHOD → gui.battle_control.controllers.hit_direction_ctrl.IHitIndicator.setVisible (Runtime class dictionary)
- gui.battle_control.controllers.hit_direction_ctrl.IHitIndicator — DECLARES_METHOD → gui.battle_control.controllers.hit_direction_ctrl.IHitIndicator.showHitDirection (Runtime class dictionary)
- gui.battle_control.controllers.hit_direction_ctrl.IHitIndicator — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.battle_control.controllers.hit_direction_ctrl — IMPORTS → gui.battle_control.controllers.hit_direction_ctrl.base (Runtime module namespace reference)
- gui.battle_control.controllers.hit_direction_ctrl — IMPORTS → gui.battle_control.controllers.hit_direction_ctrl.components (Runtime module namespace reference)
- gui.battle_control.controllers.hit_direction_ctrl — IMPORTS → gui.battle_control.controllers.hit_direction_ctrl.ctrl (Runtime module namespace reference)
- gui.battle_control.controllers.hit_direction_ctrl — IMPORTS → gui.battle_control.controllers.hit_direction_ctrl.hit_data (Runtime module namespace reference)
- gui.battle_control.controllers.hit_direction_ctrl — IMPORTS → gui.battle_control.controllers.hit_direction_ctrl.pulls (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-12T22:43:07Z | runtime_introspection | Read-only REPL inventory: 35 symbols and 37 relationships.
