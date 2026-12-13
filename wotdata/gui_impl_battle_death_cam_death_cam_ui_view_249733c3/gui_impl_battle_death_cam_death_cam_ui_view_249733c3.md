# gui.impl.battle.death_cam.death_cam_ui_view runtime API

- Module: gui.impl.battle.death_cam.death_cam_ui_view
- Status: runtime_inspected
- Last researched (UTC): 2026-12-12T22:47:32Z
- Symbols: 161
- Resources: 0

## Runtime symbols

### gui.impl.battle.death_cam.death_cam_ui_view

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 21, 
  "attribute_names": [
    "CallbackPauseManager", 
    "DeathCamEvent", 
    "DeathCamHudViewModel", 
    "DeathCamUIView", 
    "IBattleSessionProvider", 
    "IMPACT_TYPES", 
    "ImpactMarkerData", 
    "ImpactMode", 
    "KillCamInfoMarkerType", 
    "SubModelPresenter", 
    "_logger", 
    "absolute_import", 
    "decimal_round", 
    "dependency", 
    "logging"
  ]
}

### gui.impl.battle.death_cam.death_cam_ui_view.CallbackPauseManager

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "_CallbackPauseManager__addDelayedCallback", 
    "_CallbackPauseManager__funcWrapper", 
    "clearCallbacks", 
    "delayCallback", 
    "destroy", 
    "hasDelayedCallback", 
    "pauseCallbacks", 
    "resumeCallbacks", 
    "stopCallback"
  ], 
  "bases": [
    "helpers.CallbackDelayer.ICallbackDelayer"
  ]
}

### gui.impl.battle.death_cam.death_cam_ui_view.CallbackPauseManager._CallbackPauseManager__addDelayedCallback

- Kind: method
- Signature: (self, delay, func, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.death_cam.death_cam_ui_view.CallbackPauseManager"
}

### gui.impl.battle.death_cam.death_cam_ui_view.CallbackPauseManager._CallbackPauseManager__funcWrapper

- Kind: method
- Signature: (self, func, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.death_cam.death_cam_ui_view.CallbackPauseManager"
}

### gui.impl.battle.death_cam.death_cam_ui_view.CallbackPauseManager.clearCallbacks

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.death_cam.death_cam_ui_view.CallbackPauseManager"
}

### gui.impl.battle.death_cam.death_cam_ui_view.CallbackPauseManager.delayCallback

- Kind: method
- Signature: (self, delay, func, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.death_cam.death_cam_ui_view.CallbackPauseManager"
}

### gui.impl.battle.death_cam.death_cam_ui_view.CallbackPauseManager.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.death_cam.death_cam_ui_view.CallbackPauseManager"
}

### gui.impl.battle.death_cam.death_cam_ui_view.CallbackPauseManager.hasDelayedCallback

- Kind: method
- Signature: (self, func)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.death_cam.death_cam_ui_view.CallbackPauseManager"
}

### gui.impl.battle.death_cam.death_cam_ui_view.CallbackPauseManager.pauseCallbacks

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.death_cam.death_cam_ui_view.CallbackPauseManager"
}

### gui.impl.battle.death_cam.death_cam_ui_view.CallbackPauseManager.resumeCallbacks

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.death_cam.death_cam_ui_view.CallbackPauseManager"
}

### gui.impl.battle.death_cam.death_cam_ui_view.CallbackPauseManager.stopCallback

- Kind: method
- Signature: (self, func)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.death_cam.death_cam_ui_view.CallbackPauseManager"
}

### gui.impl.battle.death_cam.death_cam_ui_view.DeathCamEvent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "BEFORE_SIMULATION", 
    "DEATH_CAM_HIDDEN", 
    "DEATH_CAM_SPECTATOR_MODE", 
    "DEATH_CAM_STATE", 
    "EventType", 
    "SIMULATION_EXCL_FADES", 
    "SIMULATION_INCL_FADES", 
    "State"
  ], 
  "bases": [
    "gui.shared.events.HasCtxEvent"
  ]
}

### gui.impl.battle.death_cam.death_cam_ui_view.DeathCamHudViewModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 75, 
  "attribute_names": [
    "_initialize", 
    "getAngleFailure", 
    "getAngleImpact", 
    "getAngleRicochet", 
    "getArmorNominal", 
    "getArmorRelative", 
    "getCaliberRule", 
    "getDamageDistanceModifier", 
    "getDeathReason", 
    "getHasDistanceFalloff", 
    "getHudType", 
    "getImpactMode", 
    "getIsAdvanced", 
    "getIsKillerUnspotted", 
    "getIsMarkerVisible", 
    "getIsSimplified", 
    "getMarkerType", 
    "getModeShellIcon", 
    "getPhase", 
    "getPhaseDuration", 
    "getPhaseTimePassed", 
    "getShellArmorAngleGain", 
    "getShellCaliber", 
    "getShellDamageBasic", 
    "getShellDamageBurst", 
    "getShellDamageEffective", 
    "getShellDamageLossDistance", 
    "getShellDamageLossProtectionHe", 
    "getShellDamageLossProtectionSpallLiner", 
    "getShellDamageRandomizationFactor", 
    "getShellIcon", 
    "getShellPenetrationBasic", 
    "getShellPenetrationEffective", 
    "getShellType", 
    "getShellVelocityBasic", 
    "getShootDistance", 
    "hud", 
    "marker", 
    "setAngleFailure", 
    "setAngleImpact", 
    "setAngleRicochet", 
    "setArmorNominal", 
    "setArmorRelative", 
    "setCaliberRule", 
    "setDamageDistanceModifier", 
    "setDeathReason", 
    "setHasDistanceFalloff", 
    "setImpactMode", 
    "setIsAdvanced", 
    "setIsKillerUnspotted", 
    "setIsMarkerVisible", 
    "setIsSimplified", 
    "setModeShellIcon", 
    "setPhase", 
    "setPhaseDuration", 
    "setPhaseTimePassed", 
    "setShellArmorAngleGain", 
    "setShellCaliber", 
    "setShellDamageBasic", 
    "setShellDamageBurst", 
    "setShellDamageEffective", 
    "setShellDamageLossDistance", 
    "setShellDamageLossProtectionHe", 
    "setShellDamageLossProtectionSpallLiner", 
    "setShellDamageRandomizationFactor", 
    "setShellIcon", 
    "setShellPenetrationBasic", 
    "setShellPenetrationEffective", 
    "setShellType", 
    "setShellVelocityBasic", 
    "setShootDistance"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

### gui.impl.battle.death_cam.death_cam_ui_view.DeathCamHudViewModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.death_cam.death_cam_ui_view.DeathCamHudViewModel"
}

### gui.impl.battle.death_cam.death_cam_ui_view.DeathCamHudViewModel.getAngleFailure

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.death_cam.death_cam_ui_view.DeathCamHudViewModel"
}

### gui.impl.battle.death_cam.death_cam_ui_view.DeathCamHudViewModel.getAngleImpact

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.death_cam.death_cam_ui_view.DeathCamHudViewModel"
}

### gui.impl.battle.death_cam.death_cam_ui_view.DeathCamHudViewModel.getAngleRicochet

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.death_cam.death_cam_ui_view.DeathCamHudViewModel"
}

### gui.impl.battle.death_cam.death_cam_ui_view.DeathCamHudViewModel.getArmorNominal

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.death_cam.death_cam_ui_view.DeathCamHudViewModel"
}

### gui.impl.battle.death_cam.death_cam_ui_view.DeathCamHudViewModel.getArmorRelative

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.death_cam.death_cam_ui_view.DeathCamHudViewModel"
}

### gui.impl.battle.death_cam.death_cam_ui_view.DeathCamHudViewModel.getCaliberRule

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.death_cam.death_cam_ui_view.DeathCamHudViewModel"
}

### gui.impl.battle.death_cam.death_cam_ui_view.DeathCamHudViewModel.getDamageDistanceModifier

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.death_cam.death_cam_ui_view.DeathCamHudViewModel"
}

### gui.impl.battle.death_cam.death_cam_ui_view.DeathCamHudViewModel.getDeathReason

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.death_cam.death_cam_ui_view.DeathCamHudViewModel"
}

### gui.impl.battle.death_cam.death_cam_ui_view.DeathCamHudViewModel.getHasDistanceFalloff

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.death_cam.death_cam_ui_view.DeathCamHudViewModel"
}

### gui.impl.battle.death_cam.death_cam_ui_view.DeathCamHudViewModel.getHudType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.death_cam.death_cam_ui_view.DeathCamHudViewModel"
}

### gui.impl.battle.death_cam.death_cam_ui_view.DeathCamHudViewModel.getImpactMode

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.death_cam.death_cam_ui_view.DeathCamHudViewModel"
}

### gui.impl.battle.death_cam.death_cam_ui_view.DeathCamHudViewModel.getIsAdvanced

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.death_cam.death_cam_ui_view.DeathCamHudViewModel"
}

### gui.impl.battle.death_cam.death_cam_ui_view.DeathCamHudViewModel.getIsKillerUnspotted

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.death_cam.death_cam_ui_view.DeathCamHudViewModel"
}

### gui.impl.battle.death_cam.death_cam_ui_view.DeathCamHudViewModel.getIsMarkerVisible

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.death_cam.death_cam_ui_view.DeathCamHudViewModel"
}

### gui.impl.battle.death_cam.death_cam_ui_view.DeathCamHudViewModel.getIsSimplified

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.death_cam.death_cam_ui_view.DeathCamHudViewModel"
}

### gui.impl.battle.death_cam.death_cam_ui_view.DeathCamHudViewModel.getMarkerType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.death_cam.death_cam_ui_view.DeathCamHudViewModel"
}

### gui.impl.battle.death_cam.death_cam_ui_view.DeathCamHudViewModel.getModeShellIcon

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.death_cam.death_cam_ui_view.DeathCamHudViewModel"
}

### gui.impl.battle.death_cam.death_cam_ui_view.DeathCamHudViewModel.getPhase

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.death_cam.death_cam_ui_view.DeathCamHudViewModel"
}

### gui.impl.battle.death_cam.death_cam_ui_view.DeathCamHudViewModel.getPhaseDuration

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.death_cam.death_cam_ui_view.DeathCamHudViewModel"
}

### gui.impl.battle.death_cam.death_cam_ui_view.DeathCamHudViewModel.getPhaseTimePassed

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.death_cam.death_cam_ui_view.DeathCamHudViewModel"
}

### gui.impl.battle.death_cam.death_cam_ui_view.DeathCamHudViewModel.getShellArmorAngleGain

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.death_cam.death_cam_ui_view.DeathCamHudViewModel"
}

### gui.impl.battle.death_cam.death_cam_ui_view.DeathCamHudViewModel.getShellCaliber

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.death_cam.death_cam_ui_view.DeathCamHudViewModel"
}

### gui.impl.battle.death_cam.death_cam_ui_view.DeathCamHudViewModel.getShellDamageBasic

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.death_cam.death_cam_ui_view.DeathCamHudViewModel"
}

### gui.impl.battle.death_cam.death_cam_ui_view.DeathCamHudViewModel.getShellDamageBurst

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.death_cam.death_cam_ui_view.DeathCamHudViewModel"
}

### gui.impl.battle.death_cam.death_cam_ui_view.DeathCamHudViewModel.getShellDamageEffective

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.death_cam.death_cam_ui_view.DeathCamHudViewModel"
}

### gui.impl.battle.death_cam.death_cam_ui_view.DeathCamHudViewModel.getShellDamageLossDistance

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.death_cam.death_cam_ui_view.DeathCamHudViewModel"
}

### gui.impl.battle.death_cam.death_cam_ui_view.DeathCamHudViewModel.getShellDamageLossProtectionHe

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.death_cam.death_cam_ui_view.DeathCamHudViewModel"
}

### gui.impl.battle.death_cam.death_cam_ui_view.DeathCamHudViewModel.getShellDamageLossProtectionSpallLiner

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.death_cam.death_cam_ui_view.DeathCamHudViewModel"
}

### gui.impl.battle.death_cam.death_cam_ui_view.DeathCamHudViewModel.getShellDamageRandomizationFactor

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.death_cam.death_cam_ui_view.DeathCamHudViewModel"
}

### gui.impl.battle.death_cam.death_cam_ui_view.DeathCamHudViewModel.getShellIcon

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.death_cam.death_cam_ui_view.DeathCamHudViewModel"
}

### gui.impl.battle.death_cam.death_cam_ui_view.DeathCamHudViewModel.getShellPenetrationBasic

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.death_cam.death_cam_ui_view.DeathCamHudViewModel"
}

### gui.impl.battle.death_cam.death_cam_ui_view.DeathCamHudViewModel.getShellPenetrationEffective

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.death_cam.death_cam_ui_view.DeathCamHudViewModel"
}

### gui.impl.battle.death_cam.death_cam_ui_view.DeathCamHudViewModel.getShellType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.death_cam.death_cam_ui_view.DeathCamHudViewModel"
}

### gui.impl.battle.death_cam.death_cam_ui_view.DeathCamHudViewModel.getShellVelocityBasic

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.death_cam.death_cam_ui_view.DeathCamHudViewModel"
}

### gui.impl.battle.death_cam.death_cam_ui_view.DeathCamHudViewModel.getShootDistance

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.death_cam.death_cam_ui_view.DeathCamHudViewModel"
}

### gui.impl.battle.death_cam.death_cam_ui_view.DeathCamHudViewModel.hud

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.battle.death_cam.death_cam_ui_view.DeathCamHudViewModel"
}

### gui.impl.battle.death_cam.death_cam_ui_view.DeathCamHudViewModel.marker

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.battle.death_cam.death_cam_ui_view.DeathCamHudViewModel"
}

### gui.impl.battle.death_cam.death_cam_ui_view.DeathCamHudViewModel.setAngleFailure

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.death_cam.death_cam_ui_view.DeathCamHudViewModel"
}

### gui.impl.battle.death_cam.death_cam_ui_view.DeathCamHudViewModel.setAngleImpact

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.death_cam.death_cam_ui_view.DeathCamHudViewModel"
}

### gui.impl.battle.death_cam.death_cam_ui_view.DeathCamHudViewModel.setAngleRicochet

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.death_cam.death_cam_ui_view.DeathCamHudViewModel"
}

### gui.impl.battle.death_cam.death_cam_ui_view.DeathCamHudViewModel.setArmorNominal

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.death_cam.death_cam_ui_view.DeathCamHudViewModel"
}

### gui.impl.battle.death_cam.death_cam_ui_view.DeathCamHudViewModel.setArmorRelative

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.death_cam.death_cam_ui_view.DeathCamHudViewModel"
}

### gui.impl.battle.death_cam.death_cam_ui_view.DeathCamHudViewModel.setCaliberRule

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.death_cam.death_cam_ui_view.DeathCamHudViewModel"
}

### gui.impl.battle.death_cam.death_cam_ui_view.DeathCamHudViewModel.setDamageDistanceModifier

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.death_cam.death_cam_ui_view.DeathCamHudViewModel"
}

### gui.impl.battle.death_cam.death_cam_ui_view.DeathCamHudViewModel.setDeathReason

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.death_cam.death_cam_ui_view.DeathCamHudViewModel"
}

### gui.impl.battle.death_cam.death_cam_ui_view.DeathCamHudViewModel.setHasDistanceFalloff

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.death_cam.death_cam_ui_view.DeathCamHudViewModel"
}

### gui.impl.battle.death_cam.death_cam_ui_view.DeathCamHudViewModel.setImpactMode

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.death_cam.death_cam_ui_view.DeathCamHudViewModel"
}

### gui.impl.battle.death_cam.death_cam_ui_view.DeathCamHudViewModel.setIsAdvanced

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.death_cam.death_cam_ui_view.DeathCamHudViewModel"
}

### gui.impl.battle.death_cam.death_cam_ui_view.DeathCamHudViewModel.setIsKillerUnspotted

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.death_cam.death_cam_ui_view.DeathCamHudViewModel"
}

### gui.impl.battle.death_cam.death_cam_ui_view.DeathCamHudViewModel.setIsMarkerVisible

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.death_cam.death_cam_ui_view.DeathCamHudViewModel"
}

### gui.impl.battle.death_cam.death_cam_ui_view.DeathCamHudViewModel.setIsSimplified

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.death_cam.death_cam_ui_view.DeathCamHudViewModel"
}

### gui.impl.battle.death_cam.death_cam_ui_view.DeathCamHudViewModel.setModeShellIcon

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.death_cam.death_cam_ui_view.DeathCamHudViewModel"
}

### gui.impl.battle.death_cam.death_cam_ui_view.DeathCamHudViewModel.setPhase

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.death_cam.death_cam_ui_view.DeathCamHudViewModel"
}

### gui.impl.battle.death_cam.death_cam_ui_view.DeathCamHudViewModel.setPhaseDuration

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.death_cam.death_cam_ui_view.DeathCamHudViewModel"
}

### gui.impl.battle.death_cam.death_cam_ui_view.DeathCamHudViewModel.setPhaseTimePassed

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.death_cam.death_cam_ui_view.DeathCamHudViewModel"
}

### gui.impl.battle.death_cam.death_cam_ui_view.DeathCamHudViewModel.setShellArmorAngleGain

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.death_cam.death_cam_ui_view.DeathCamHudViewModel"
}

### gui.impl.battle.death_cam.death_cam_ui_view.DeathCamHudViewModel.setShellCaliber

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.death_cam.death_cam_ui_view.DeathCamHudViewModel"
}

### gui.impl.battle.death_cam.death_cam_ui_view.DeathCamHudViewModel.setShellDamageBasic

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.death_cam.death_cam_ui_view.DeathCamHudViewModel"
}

### gui.impl.battle.death_cam.death_cam_ui_view.DeathCamHudViewModel.setShellDamageBurst

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.death_cam.death_cam_ui_view.DeathCamHudViewModel"
}

### gui.impl.battle.death_cam.death_cam_ui_view.DeathCamHudViewModel.setShellDamageEffective

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.death_cam.death_cam_ui_view.DeathCamHudViewModel"
}

### gui.impl.battle.death_cam.death_cam_ui_view.DeathCamHudViewModel.setShellDamageLossDistance

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.death_cam.death_cam_ui_view.DeathCamHudViewModel"
}

### gui.impl.battle.death_cam.death_cam_ui_view.DeathCamHudViewModel.setShellDamageLossProtectionHe

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.death_cam.death_cam_ui_view.DeathCamHudViewModel"
}

### gui.impl.battle.death_cam.death_cam_ui_view.DeathCamHudViewModel.setShellDamageLossProtectionSpallLiner

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.death_cam.death_cam_ui_view.DeathCamHudViewModel"
}

### gui.impl.battle.death_cam.death_cam_ui_view.DeathCamHudViewModel.setShellDamageRandomizationFactor

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.death_cam.death_cam_ui_view.DeathCamHudViewModel"
}

### gui.impl.battle.death_cam.death_cam_ui_view.DeathCamHudViewModel.setShellIcon

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.death_cam.death_cam_ui_view.DeathCamHudViewModel"
}

### gui.impl.battle.death_cam.death_cam_ui_view.DeathCamHudViewModel.setShellPenetrationBasic

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.death_cam.death_cam_ui_view.DeathCamHudViewModel"
}

### gui.impl.battle.death_cam.death_cam_ui_view.DeathCamHudViewModel.setShellPenetrationEffective

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.death_cam.death_cam_ui_view.DeathCamHudViewModel"
}

### gui.impl.battle.death_cam.death_cam_ui_view.DeathCamHudViewModel.setShellType

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.death_cam.death_cam_ui_view.DeathCamHudViewModel"
}

### gui.impl.battle.death_cam.death_cam_ui_view.DeathCamHudViewModel.setShellVelocityBasic

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.death_cam.death_cam_ui_view.DeathCamHudViewModel"
}

### gui.impl.battle.death_cam.death_cam_ui_view.DeathCamHudViewModel.setShootDistance

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.death_cam.death_cam_ui_view.DeathCamHudViewModel"
}

### gui.impl.battle.death_cam.death_cam_ui_view.DeathCamUIView

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 21, 
  "attribute_names": [
    "_DISPLAY_DELAY", 
    "_DeathCamUIView__barsVisibility", 
    "_DeathCamUIView__callbackDelayer", 
    "_DeathCamUIView__guiSessionProvider", 
    "_DeathCamUIView__isSceneRunning", 
    "_DeathCamUIView__onKillCamStateChanged", 
    "_DeathCamUIView__onMarkerDisplayChanged", 
    "_DeathCamUIView__timerSeconds", 
    "_DeathCamUIView__triggerFinalPhase", 
    "_UPDATE_TIMER_TICK", 
    "finalize", 
    "initialize", 
    "resetDisplay", 
    "startDisplayTimer", 
    "updatePauseText", 
    "updateTimerCallback", 
    "viewModel"
  ], 
  "bases": [
    "frameworks.wulf.view.submodel_presenter.SubModelPresenter"
  ]
}

### gui.impl.battle.death_cam.death_cam_ui_view.DeathCamUIView._DeathCamUIView__barsVisibility

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.death_cam.death_cam_ui_view.DeathCamUIView"
}

### gui.impl.battle.death_cam.death_cam_ui_view.DeathCamUIView._DeathCamUIView__onKillCamStateChanged

- Kind: method
- Signature: (self, killCamState, totalSceneDuration)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.death_cam.death_cam_ui_view.DeathCamUIView"
}

### gui.impl.battle.death_cam.death_cam_ui_view.DeathCamUIView._DeathCamUIView__onMarkerDisplayChanged

- Kind: method
- Signature: (self, markerType, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.death_cam.death_cam_ui_view.DeathCamUIView"
}

### gui.impl.battle.death_cam.death_cam_ui_view.DeathCamUIView._DeathCamUIView__triggerFinalPhase

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.death_cam.death_cam_ui_view.DeathCamUIView"
}

### gui.impl.battle.death_cam.death_cam_ui_view.DeathCamUIView.finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.death_cam.death_cam_ui_view.DeathCamUIView"
}

### gui.impl.battle.death_cam.death_cam_ui_view.DeathCamUIView.initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.death_cam.death_cam_ui_view.DeathCamUIView"
}

### gui.impl.battle.death_cam.death_cam_ui_view.DeathCamUIView.resetDisplay

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.death_cam.death_cam_ui_view.DeathCamUIView"
}

### gui.impl.battle.death_cam.death_cam_ui_view.DeathCamUIView.startDisplayTimer

- Kind: method
- Signature: (self, seconds)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.death_cam.death_cam_ui_view.DeathCamUIView"
}

### gui.impl.battle.death_cam.death_cam_ui_view.DeathCamUIView.updatePauseText

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.death_cam.death_cam_ui_view.DeathCamUIView"
}

### gui.impl.battle.death_cam.death_cam_ui_view.DeathCamUIView.updateTimerCallback

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.death_cam.death_cam_ui_view.DeathCamUIView"
}

### gui.impl.battle.death_cam.death_cam_ui_view.DeathCamUIView.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.battle.death_cam.death_cam_ui_view.DeathCamUIView"
}

### gui.impl.battle.death_cam.death_cam_ui_view.IBattleSessionProvider

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 41, 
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

### gui.impl.battle.death_cam.death_cam_ui_view.IBattleSessionProvider.addArenaCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.death_cam.death_cam_ui_view.IBattleSessionProvider"
}

### gui.impl.battle.death_cam.death_cam_ui_view.IBattleSessionProvider.addHitDirection

- Kind: method
- Signature: (self, hitDirYaw, attackerID, damage, isBlocked, critFlags, isHighExplosive, damagedID, attackReasonID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.death_cam.death_cam_ui_view.IBattleSessionProvider"
}

### gui.impl.battle.death_cam.death_cam_ui_view.IBattleSessionProvider.addViewComponent

- Kind: method
- Signature: (self, componentID, component, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.death_cam.death_cam_ui_view.IBattleSessionProvider"
}

### gui.impl.battle.death_cam.death_cam_ui_view.IBattleSessionProvider.arenaVisitor

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.battle.death_cam.death_cam_ui_view.IBattleSessionProvider"
}

### gui.impl.battle.death_cam.death_cam_ui_view.IBattleSessionProvider.battleCache

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.battle.death_cam.death_cam_ui_view.IBattleSessionProvider"
}

### gui.impl.battle.death_cam.death_cam_ui_view.IBattleSessionProvider.dynamic

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.battle.death_cam.death_cam_ui_view.IBattleSessionProvider"
}

### gui.impl.battle.death_cam.death_cam_ui_view.IBattleSessionProvider.exit

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.death_cam.death_cam_ui_view.IBattleSessionProvider"
}

### gui.impl.battle.death_cam.death_cam_ui_view.IBattleSessionProvider.getArenaDP

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.death_cam.death_cam_ui_view.IBattleSessionProvider"
}

### gui.impl.battle.death_cam.death_cam_ui_view.IBattleSessionProvider.getCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.death_cam.death_cam_ui_view.IBattleSessionProvider"
}

### gui.impl.battle.death_cam.death_cam_ui_view.IBattleSessionProvider.getExitResult

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.death_cam.death_cam_ui_view.IBattleSessionProvider"
}

### gui.impl.battle.death_cam.death_cam_ui_view.IBattleSessionProvider.handleContexChatCommand

- Kind: method
- Signature: (self, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.death_cam.death_cam_ui_view.IBattleSessionProvider"
}

### gui.impl.battle.death_cam.death_cam_ui_view.IBattleSessionProvider.handleShortcutChatCommand

- Kind: method
- Signature: (self, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.death_cam.death_cam_ui_view.IBattleSessionProvider"
}

### gui.impl.battle.death_cam.death_cam_ui_view.IBattleSessionProvider.invalidateVehicleState

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.death_cam.death_cam_ui_view.IBattleSessionProvider"
}

### gui.impl.battle.death_cam.death_cam_ui_view.IBattleSessionProvider.invitations

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.battle.death_cam.death_cam_ui_view.IBattleSessionProvider"
}

### gui.impl.battle.death_cam.death_cam_ui_view.IBattleSessionProvider.isReplayPlaying

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.battle.death_cam.death_cam_ui_view.IBattleSessionProvider"
}

### gui.impl.battle.death_cam.death_cam_ui_view.IBattleSessionProvider.movingToRespawnBase

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.death_cam.death_cam_ui_view.IBattleSessionProvider"
}

### gui.impl.battle.death_cam.death_cam_ui_view.IBattleSessionProvider.registerViewComponents

- Kind: method
- Signature: (self, *data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.death_cam.death_cam_ui_view.IBattleSessionProvider"
}

### gui.impl.battle.death_cam.death_cam_ui_view.IBattleSessionProvider.registerViewComponentsCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.death_cam.death_cam_ui_view.IBattleSessionProvider"
}

### gui.impl.battle.death_cam.death_cam_ui_view.IBattleSessionProvider.removeArenaCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.death_cam.death_cam_ui_view.IBattleSessionProvider"
}

### gui.impl.battle.death_cam.death_cam_ui_view.IBattleSessionProvider.removeViewComponent

- Kind: method
- Signature: (self, componentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.death_cam.death_cam_ui_view.IBattleSessionProvider"
}

### gui.impl.battle.death_cam.death_cam_ui_view.IBattleSessionProvider.repairPointAction

- Kind: method
- Signature: (self, repairPointIndex, action, nextActionTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.death_cam.death_cam_ui_view.IBattleSessionProvider"
}

### gui.impl.battle.death_cam.death_cam_ui_view.IBattleSessionProvider.sendRequest

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.death_cam.death_cam_ui_view.IBattleSessionProvider"
}

### gui.impl.battle.death_cam.death_cam_ui_view.IBattleSessionProvider.setPlayerVehicle

- Kind: method
- Signature: (self, vID, vDesc)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.death_cam.death_cam_ui_view.IBattleSessionProvider"
}

### gui.impl.battle.death_cam.death_cam_ui_view.IBattleSessionProvider.setVehicleHealth

- Kind: method
- Signature: (self, isPlayerVehicle, vehicleID, newHealth, attackerID, attackReasonID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.death_cam.death_cam_ui_view.IBattleSessionProvider"
}

### gui.impl.battle.death_cam.death_cam_ui_view.IBattleSessionProvider.shared

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.battle.death_cam.death_cam_ui_view.IBattleSessionProvider"
}

### gui.impl.battle.death_cam.death_cam_ui_view.IBattleSessionProvider.start

- Kind: method
- Signature: (self, setup)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.death_cam.death_cam_ui_view.IBattleSessionProvider"
}

### gui.impl.battle.death_cam.death_cam_ui_view.IBattleSessionProvider.startVehicleVisual

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.death_cam.death_cam_ui_view.IBattleSessionProvider"
}

### gui.impl.battle.death_cam.death_cam_ui_view.IBattleSessionProvider.stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.death_cam.death_cam_ui_view.IBattleSessionProvider"
}

### gui.impl.battle.death_cam.death_cam_ui_view.IBattleSessionProvider.stopVehicleVisual

- Kind: method
- Signature: (self, vehicleID, isPlayerVehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.death_cam.death_cam_ui_view.IBattleSessionProvider"
}

### gui.impl.battle.death_cam.death_cam_ui_view.IBattleSessionProvider.switchToPostmortem

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.death_cam.death_cam_ui_view.IBattleSessionProvider"
}

### gui.impl.battle.death_cam.death_cam_ui_view.IBattleSessionProvider.switchVehicle

- Kind: method
- Signature: (self, vehicleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.death_cam.death_cam_ui_view.IBattleSessionProvider"
}

### gui.impl.battle.death_cam.death_cam_ui_view.IBattleSessionProvider.updateAvatarPrivateStats

- Kind: method
- Signature: (self, stats)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.death_cam.death_cam_ui_view.IBattleSessionProvider"
}

### gui.impl.battle.death_cam.death_cam_ui_view.IBattleSessionProvider.updateObservedVehicleData

- Kind: method
- Signature: (self, vID, extraData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.death_cam.death_cam_ui_view.IBattleSessionProvider"
}

### gui.impl.battle.death_cam.death_cam_ui_view.IBattleSessionProvider.updateVehicleEffects

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.death_cam.death_cam_ui_view.IBattleSessionProvider"
}

### gui.impl.battle.death_cam.death_cam_ui_view.IBattleSessionProvider.updateVehicleQuickShellChanger

- Kind: method
- Signature: (self, isActive)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.death_cam.death_cam_ui_view.IBattleSessionProvider"
}

### gui.impl.battle.death_cam.death_cam_ui_view.IMPACT_TYPES

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "LEGACY_HE", 
    "MODERN_HE", 
    "NON_PENETRATION_DAMAGE", 
    "PENETRATION"
  ], 
  "bases": []
}

### gui.impl.battle.death_cam.death_cam_ui_view.ImpactMarkerData

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

ImpactMarkerData(projectile, phaseDuration, impactType, victimIsNotSpotted, relativeArmor, causeOfDeath)

Attributes JSON:
{
  "attribute_count": 18, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "causeOfDeath", 
    "impactType", 
    "phaseDuration", 
    "projectile", 
    "relativeArmor", 
    "victimIsNotSpotted"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

### gui.impl.battle.death_cam.death_cam_ui_view.ImpactMarkerData._asdict

- Kind: method
- Signature: (t)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.death_cam.death_cam_ui_view.ImpactMarkerData"
}

### gui.impl.battle.death_cam.death_cam_ui_view.ImpactMarkerData._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new ImpactMarkerData object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "gui.impl.battle.death_cam.death_cam_ui_view.ImpactMarkerData"
}

### gui.impl.battle.death_cam.death_cam_ui_view.ImpactMarkerData._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new ImpactMarkerData object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "gui.impl.battle.death_cam.death_cam_ui_view.ImpactMarkerData"
}

### gui.impl.battle.death_cam.death_cam_ui_view.ImpactMarkerData.causeOfDeath

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 5

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.battle.death_cam.death_cam_ui_view.ImpactMarkerData"
}

### gui.impl.battle.death_cam.death_cam_ui_view.ImpactMarkerData.impactType

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 2

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.battle.death_cam.death_cam_ui_view.ImpactMarkerData"
}

### gui.impl.battle.death_cam.death_cam_ui_view.ImpactMarkerData.phaseDuration

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 1

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.battle.death_cam.death_cam_ui_view.ImpactMarkerData"
}

### gui.impl.battle.death_cam.death_cam_ui_view.ImpactMarkerData.projectile

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 0

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.battle.death_cam.death_cam_ui_view.ImpactMarkerData"
}

### gui.impl.battle.death_cam.death_cam_ui_view.ImpactMarkerData.relativeArmor

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 4

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.battle.death_cam.death_cam_ui_view.ImpactMarkerData"
}

### gui.impl.battle.death_cam.death_cam_ui_view.ImpactMarkerData.victimIsNotSpotted

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 3

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.battle.death_cam.death_cam_ui_view.ImpactMarkerData"
}

### gui.impl.battle.death_cam.death_cam_ui_view.ImpactMode

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 15, 
  "attribute_names": [
    "LEGACYHE", 
    "MODERNHE", 
    "NONPENETRATIONDAMAGE", 
    "PENETRATION", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### gui.impl.battle.death_cam.death_cam_ui_view.KillCamInfoMarkerType

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 15, 
  "attribute_names": [
    "DISTANCE", 
    "GUN", 
    "HIDDEN", 
    "IMPACT", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### gui.impl.battle.death_cam.death_cam_ui_view.SubModelPresenter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 20, 
  "attribute_names": [
    "_SubModelPresenter__isLoaded", 
    "_SubModelPresenter__parentView", 
    "_SubModelPresenter__viewModel", 
    "clear", 
    "createContextMenu", 
    "createContextMenuContent", 
    "createPopOver", 
    "createPopOverContent", 
    "createToolTip", 
    "createToolTipContent", 
    "finalize", 
    "getParentWindow", 
    "getViewModel", 
    "initialize", 
    "isLoaded", 
    "parentView"
  ], 
  "bases": [
    "helpers.events_handler.EventsHandler"
  ]
}

### gui.impl.battle.death_cam.death_cam_ui_view.SubModelPresenter.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.death_cam.death_cam_ui_view.SubModelPresenter"
}

### gui.impl.battle.death_cam.death_cam_ui_view.SubModelPresenter.createContextMenu

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.death_cam.death_cam_ui_view.SubModelPresenter"
}

### gui.impl.battle.death_cam.death_cam_ui_view.SubModelPresenter.createContextMenuContent

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.death_cam.death_cam_ui_view.SubModelPresenter"
}

### gui.impl.battle.death_cam.death_cam_ui_view.SubModelPresenter.createPopOver

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.death_cam.death_cam_ui_view.SubModelPresenter"
}

### gui.impl.battle.death_cam.death_cam_ui_view.SubModelPresenter.createPopOverContent

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.death_cam.death_cam_ui_view.SubModelPresenter"
}

### gui.impl.battle.death_cam.death_cam_ui_view.SubModelPresenter.createToolTip

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.death_cam.death_cam_ui_view.SubModelPresenter"
}

### gui.impl.battle.death_cam.death_cam_ui_view.SubModelPresenter.createToolTipContent

- Kind: method
- Signature: (self, event, contentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.death_cam.death_cam_ui_view.SubModelPresenter"
}

### gui.impl.battle.death_cam.death_cam_ui_view.SubModelPresenter.finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.death_cam.death_cam_ui_view.SubModelPresenter"
}

### gui.impl.battle.death_cam.death_cam_ui_view.SubModelPresenter.getParentWindow

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.death_cam.death_cam_ui_view.SubModelPresenter"
}

### gui.impl.battle.death_cam.death_cam_ui_view.SubModelPresenter.getViewModel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.death_cam.death_cam_ui_view.SubModelPresenter"
}

### gui.impl.battle.death_cam.death_cam_ui_view.SubModelPresenter.initialize

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.death_cam.death_cam_ui_view.SubModelPresenter"
}

### gui.impl.battle.death_cam.death_cam_ui_view.SubModelPresenter.isLoaded

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.battle.death_cam.death_cam_ui_view.SubModelPresenter"
}

### gui.impl.battle.death_cam.death_cam_ui_view.SubModelPresenter.parentView

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.battle.death_cam.death_cam_ui_view.SubModelPresenter"
}

### gui.impl.battle.death_cam.death_cam_ui_view._logger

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

### gui.impl.battle.death_cam.death_cam_ui_view.decimal_round

- Kind: function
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

- gui.impl.battle.death_cam.death_cam_ui_view.CallbackPauseManager — DECLARES_METHOD → gui.impl.battle.death_cam.death_cam_ui_view.CallbackPauseManager._CallbackPauseManager__addDelayedCallback (Runtime class dictionary)
- gui.impl.battle.death_cam.death_cam_ui_view.CallbackPauseManager — DECLARES_METHOD → gui.impl.battle.death_cam.death_cam_ui_view.CallbackPauseManager._CallbackPauseManager__funcWrapper (Runtime class dictionary)
- gui.impl.battle.death_cam.death_cam_ui_view.CallbackPauseManager — DECLARES_METHOD → gui.impl.battle.death_cam.death_cam_ui_view.CallbackPauseManager.clearCallbacks (Runtime class dictionary)
- gui.impl.battle.death_cam.death_cam_ui_view.CallbackPauseManager — DECLARES_METHOD → gui.impl.battle.death_cam.death_cam_ui_view.CallbackPauseManager.delayCallback (Runtime class dictionary)
- gui.impl.battle.death_cam.death_cam_ui_view.CallbackPauseManager — DECLARES_METHOD → gui.impl.battle.death_cam.death_cam_ui_view.CallbackPauseManager.destroy (Runtime class dictionary)
- gui.impl.battle.death_cam.death_cam_ui_view.CallbackPauseManager — DECLARES_METHOD → gui.impl.battle.death_cam.death_cam_ui_view.CallbackPauseManager.hasDelayedCallback (Runtime class dictionary)
- gui.impl.battle.death_cam.death_cam_ui_view.CallbackPauseManager — DECLARES_METHOD → gui.impl.battle.death_cam.death_cam_ui_view.CallbackPauseManager.pauseCallbacks (Runtime class dictionary)
- gui.impl.battle.death_cam.death_cam_ui_view.CallbackPauseManager — DECLARES_METHOD → gui.impl.battle.death_cam.death_cam_ui_view.CallbackPauseManager.resumeCallbacks (Runtime class dictionary)
- gui.impl.battle.death_cam.death_cam_ui_view.CallbackPauseManager — DECLARES_METHOD → gui.impl.battle.death_cam.death_cam_ui_view.CallbackPauseManager.stopCallback (Runtime class dictionary)
- gui.impl.battle.death_cam.death_cam_ui_view.CallbackPauseManager — INHERITS → helpers.CallbackDelayer.ICallbackDelayer (Runtime class __bases__)
- gui.impl.battle.death_cam.death_cam_ui_view.DeathCamEvent — INHERITS → gui.shared.events.HasCtxEvent (Runtime class __bases__)
- gui.impl.battle.death_cam.death_cam_ui_view.DeathCamHudViewModel — DECLARES_METHOD → gui.impl.battle.death_cam.death_cam_ui_view.DeathCamHudViewModel._initialize (Runtime class dictionary)
- gui.impl.battle.death_cam.death_cam_ui_view.DeathCamHudViewModel — DECLARES_METHOD → gui.impl.battle.death_cam.death_cam_ui_view.DeathCamHudViewModel.getAngleFailure (Runtime class dictionary)
- gui.impl.battle.death_cam.death_cam_ui_view.DeathCamHudViewModel — DECLARES_METHOD → gui.impl.battle.death_cam.death_cam_ui_view.DeathCamHudViewModel.getAngleImpact (Runtime class dictionary)
- gui.impl.battle.death_cam.death_cam_ui_view.DeathCamHudViewModel — DECLARES_METHOD → gui.impl.battle.death_cam.death_cam_ui_view.DeathCamHudViewModel.getAngleRicochet (Runtime class dictionary)
- gui.impl.battle.death_cam.death_cam_ui_view.DeathCamHudViewModel — DECLARES_METHOD → gui.impl.battle.death_cam.death_cam_ui_view.DeathCamHudViewModel.getArmorNominal (Runtime class dictionary)
- gui.impl.battle.death_cam.death_cam_ui_view.DeathCamHudViewModel — DECLARES_METHOD → gui.impl.battle.death_cam.death_cam_ui_view.DeathCamHudViewModel.getArmorRelative (Runtime class dictionary)
- gui.impl.battle.death_cam.death_cam_ui_view.DeathCamHudViewModel — DECLARES_METHOD → gui.impl.battle.death_cam.death_cam_ui_view.DeathCamHudViewModel.getCaliberRule (Runtime class dictionary)
- gui.impl.battle.death_cam.death_cam_ui_view.DeathCamHudViewModel — DECLARES_METHOD → gui.impl.battle.death_cam.death_cam_ui_view.DeathCamHudViewModel.getDamageDistanceModifier (Runtime class dictionary)
- gui.impl.battle.death_cam.death_cam_ui_view.DeathCamHudViewModel — DECLARES_METHOD → gui.impl.battle.death_cam.death_cam_ui_view.DeathCamHudViewModel.getDeathReason (Runtime class dictionary)
- gui.impl.battle.death_cam.death_cam_ui_view.DeathCamHudViewModel — DECLARES_METHOD → gui.impl.battle.death_cam.death_cam_ui_view.DeathCamHudViewModel.getHasDistanceFalloff (Runtime class dictionary)
- gui.impl.battle.death_cam.death_cam_ui_view.DeathCamHudViewModel — DECLARES_METHOD → gui.impl.battle.death_cam.death_cam_ui_view.DeathCamHudViewModel.getHudType (Runtime class dictionary)
- gui.impl.battle.death_cam.death_cam_ui_view.DeathCamHudViewModel — DECLARES_METHOD → gui.impl.battle.death_cam.death_cam_ui_view.DeathCamHudViewModel.getImpactMode (Runtime class dictionary)
- gui.impl.battle.death_cam.death_cam_ui_view.DeathCamHudViewModel — DECLARES_METHOD → gui.impl.battle.death_cam.death_cam_ui_view.DeathCamHudViewModel.getIsAdvanced (Runtime class dictionary)
- gui.impl.battle.death_cam.death_cam_ui_view.DeathCamHudViewModel — DECLARES_METHOD → gui.impl.battle.death_cam.death_cam_ui_view.DeathCamHudViewModel.getIsKillerUnspotted (Runtime class dictionary)
- gui.impl.battle.death_cam.death_cam_ui_view.DeathCamHudViewModel — DECLARES_METHOD → gui.impl.battle.death_cam.death_cam_ui_view.DeathCamHudViewModel.getIsMarkerVisible (Runtime class dictionary)
- gui.impl.battle.death_cam.death_cam_ui_view.DeathCamHudViewModel — DECLARES_METHOD → gui.impl.battle.death_cam.death_cam_ui_view.DeathCamHudViewModel.getIsSimplified (Runtime class dictionary)
- gui.impl.battle.death_cam.death_cam_ui_view.DeathCamHudViewModel — DECLARES_METHOD → gui.impl.battle.death_cam.death_cam_ui_view.DeathCamHudViewModel.getMarkerType (Runtime class dictionary)
- gui.impl.battle.death_cam.death_cam_ui_view.DeathCamHudViewModel — DECLARES_METHOD → gui.impl.battle.death_cam.death_cam_ui_view.DeathCamHudViewModel.getModeShellIcon (Runtime class dictionary)
- gui.impl.battle.death_cam.death_cam_ui_view.DeathCamHudViewModel — DECLARES_METHOD → gui.impl.battle.death_cam.death_cam_ui_view.DeathCamHudViewModel.getPhase (Runtime class dictionary)
- gui.impl.battle.death_cam.death_cam_ui_view.DeathCamHudViewModel — DECLARES_METHOD → gui.impl.battle.death_cam.death_cam_ui_view.DeathCamHudViewModel.getPhaseDuration (Runtime class dictionary)
- gui.impl.battle.death_cam.death_cam_ui_view.DeathCamHudViewModel — DECLARES_METHOD → gui.impl.battle.death_cam.death_cam_ui_view.DeathCamHudViewModel.getPhaseTimePassed (Runtime class dictionary)
- gui.impl.battle.death_cam.death_cam_ui_view.DeathCamHudViewModel — DECLARES_METHOD → gui.impl.battle.death_cam.death_cam_ui_view.DeathCamHudViewModel.getShellArmorAngleGain (Runtime class dictionary)
- gui.impl.battle.death_cam.death_cam_ui_view.DeathCamHudViewModel — DECLARES_METHOD → gui.impl.battle.death_cam.death_cam_ui_view.DeathCamHudViewModel.getShellCaliber (Runtime class dictionary)
- gui.impl.battle.death_cam.death_cam_ui_view.DeathCamHudViewModel — DECLARES_METHOD → gui.impl.battle.death_cam.death_cam_ui_view.DeathCamHudViewModel.getShellDamageBasic (Runtime class dictionary)
- gui.impl.battle.death_cam.death_cam_ui_view.DeathCamHudViewModel — DECLARES_METHOD → gui.impl.battle.death_cam.death_cam_ui_view.DeathCamHudViewModel.getShellDamageBurst (Runtime class dictionary)
- gui.impl.battle.death_cam.death_cam_ui_view.DeathCamHudViewModel — DECLARES_METHOD → gui.impl.battle.death_cam.death_cam_ui_view.DeathCamHudViewModel.getShellDamageEffective (Runtime class dictionary)
- gui.impl.battle.death_cam.death_cam_ui_view.DeathCamHudViewModel — DECLARES_METHOD → gui.impl.battle.death_cam.death_cam_ui_view.DeathCamHudViewModel.getShellDamageLossDistance (Runtime class dictionary)
- gui.impl.battle.death_cam.death_cam_ui_view.DeathCamHudViewModel — DECLARES_METHOD → gui.impl.battle.death_cam.death_cam_ui_view.DeathCamHudViewModel.getShellDamageLossProtectionHe (Runtime class dictionary)
- gui.impl.battle.death_cam.death_cam_ui_view.DeathCamHudViewModel — DECLARES_METHOD → gui.impl.battle.death_cam.death_cam_ui_view.DeathCamHudViewModel.getShellDamageLossProtectionSpallLiner (Runtime class dictionary)
- gui.impl.battle.death_cam.death_cam_ui_view.DeathCamHudViewModel — DECLARES_METHOD → gui.impl.battle.death_cam.death_cam_ui_view.DeathCamHudViewModel.getShellDamageRandomizationFactor (Runtime class dictionary)
- gui.impl.battle.death_cam.death_cam_ui_view.DeathCamHudViewModel — DECLARES_METHOD → gui.impl.battle.death_cam.death_cam_ui_view.DeathCamHudViewModel.getShellIcon (Runtime class dictionary)
- gui.impl.battle.death_cam.death_cam_ui_view.DeathCamHudViewModel — DECLARES_METHOD → gui.impl.battle.death_cam.death_cam_ui_view.DeathCamHudViewModel.getShellPenetrationBasic (Runtime class dictionary)
- gui.impl.battle.death_cam.death_cam_ui_view.DeathCamHudViewModel — DECLARES_METHOD → gui.impl.battle.death_cam.death_cam_ui_view.DeathCamHudViewModel.getShellPenetrationEffective (Runtime class dictionary)
- gui.impl.battle.death_cam.death_cam_ui_view.DeathCamHudViewModel — DECLARES_METHOD → gui.impl.battle.death_cam.death_cam_ui_view.DeathCamHudViewModel.getShellType (Runtime class dictionary)
- gui.impl.battle.death_cam.death_cam_ui_view.DeathCamHudViewModel — DECLARES_METHOD → gui.impl.battle.death_cam.death_cam_ui_view.DeathCamHudViewModel.getShellVelocityBasic (Runtime class dictionary)
- gui.impl.battle.death_cam.death_cam_ui_view.DeathCamHudViewModel — DECLARES_METHOD → gui.impl.battle.death_cam.death_cam_ui_view.DeathCamHudViewModel.getShootDistance (Runtime class dictionary)
- gui.impl.battle.death_cam.death_cam_ui_view.DeathCamHudViewModel — DECLARES_METHOD → gui.impl.battle.death_cam.death_cam_ui_view.DeathCamHudViewModel.setAngleFailure (Runtime class dictionary)
- gui.impl.battle.death_cam.death_cam_ui_view.DeathCamHudViewModel — DECLARES_METHOD → gui.impl.battle.death_cam.death_cam_ui_view.DeathCamHudViewModel.setAngleImpact (Runtime class dictionary)
- gui.impl.battle.death_cam.death_cam_ui_view.DeathCamHudViewModel — DECLARES_METHOD → gui.impl.battle.death_cam.death_cam_ui_view.DeathCamHudViewModel.setAngleRicochet (Runtime class dictionary)
- gui.impl.battle.death_cam.death_cam_ui_view.DeathCamHudViewModel — DECLARES_METHOD → gui.impl.battle.death_cam.death_cam_ui_view.DeathCamHudViewModel.setArmorNominal (Runtime class dictionary)
- gui.impl.battle.death_cam.death_cam_ui_view.DeathCamHudViewModel — DECLARES_METHOD → gui.impl.battle.death_cam.death_cam_ui_view.DeathCamHudViewModel.setArmorRelative (Runtime class dictionary)
- gui.impl.battle.death_cam.death_cam_ui_view.DeathCamHudViewModel — DECLARES_METHOD → gui.impl.battle.death_cam.death_cam_ui_view.DeathCamHudViewModel.setCaliberRule (Runtime class dictionary)
- gui.impl.battle.death_cam.death_cam_ui_view.DeathCamHudViewModel — DECLARES_METHOD → gui.impl.battle.death_cam.death_cam_ui_view.DeathCamHudViewModel.setDamageDistanceModifier (Runtime class dictionary)
- gui.impl.battle.death_cam.death_cam_ui_view.DeathCamHudViewModel — DECLARES_METHOD → gui.impl.battle.death_cam.death_cam_ui_view.DeathCamHudViewModel.setDeathReason (Runtime class dictionary)
- gui.impl.battle.death_cam.death_cam_ui_view.DeathCamHudViewModel — DECLARES_METHOD → gui.impl.battle.death_cam.death_cam_ui_view.DeathCamHudViewModel.setHasDistanceFalloff (Runtime class dictionary)
- gui.impl.battle.death_cam.death_cam_ui_view.DeathCamHudViewModel — DECLARES_METHOD → gui.impl.battle.death_cam.death_cam_ui_view.DeathCamHudViewModel.setImpactMode (Runtime class dictionary)
- gui.impl.battle.death_cam.death_cam_ui_view.DeathCamHudViewModel — DECLARES_METHOD → gui.impl.battle.death_cam.death_cam_ui_view.DeathCamHudViewModel.setIsAdvanced (Runtime class dictionary)
- gui.impl.battle.death_cam.death_cam_ui_view.DeathCamHudViewModel — DECLARES_METHOD → gui.impl.battle.death_cam.death_cam_ui_view.DeathCamHudViewModel.setIsKillerUnspotted (Runtime class dictionary)
- gui.impl.battle.death_cam.death_cam_ui_view.DeathCamHudViewModel — DECLARES_METHOD → gui.impl.battle.death_cam.death_cam_ui_view.DeathCamHudViewModel.setIsMarkerVisible (Runtime class dictionary)
- gui.impl.battle.death_cam.death_cam_ui_view.DeathCamHudViewModel — DECLARES_METHOD → gui.impl.battle.death_cam.death_cam_ui_view.DeathCamHudViewModel.setIsSimplified (Runtime class dictionary)
- gui.impl.battle.death_cam.death_cam_ui_view.DeathCamHudViewModel — DECLARES_METHOD → gui.impl.battle.death_cam.death_cam_ui_view.DeathCamHudViewModel.setModeShellIcon (Runtime class dictionary)
- gui.impl.battle.death_cam.death_cam_ui_view.DeathCamHudViewModel — DECLARES_METHOD → gui.impl.battle.death_cam.death_cam_ui_view.DeathCamHudViewModel.setPhase (Runtime class dictionary)
- gui.impl.battle.death_cam.death_cam_ui_view.DeathCamHudViewModel — DECLARES_METHOD → gui.impl.battle.death_cam.death_cam_ui_view.DeathCamHudViewModel.setPhaseDuration (Runtime class dictionary)
- gui.impl.battle.death_cam.death_cam_ui_view.DeathCamHudViewModel — DECLARES_METHOD → gui.impl.battle.death_cam.death_cam_ui_view.DeathCamHudViewModel.setPhaseTimePassed (Runtime class dictionary)
- gui.impl.battle.death_cam.death_cam_ui_view.DeathCamHudViewModel — DECLARES_METHOD → gui.impl.battle.death_cam.death_cam_ui_view.DeathCamHudViewModel.setShellArmorAngleGain (Runtime class dictionary)
- gui.impl.battle.death_cam.death_cam_ui_view.DeathCamHudViewModel — DECLARES_METHOD → gui.impl.battle.death_cam.death_cam_ui_view.DeathCamHudViewModel.setShellCaliber (Runtime class dictionary)
- gui.impl.battle.death_cam.death_cam_ui_view.DeathCamHudViewModel — DECLARES_METHOD → gui.impl.battle.death_cam.death_cam_ui_view.DeathCamHudViewModel.setShellDamageBasic (Runtime class dictionary)
- gui.impl.battle.death_cam.death_cam_ui_view.DeathCamHudViewModel — DECLARES_METHOD → gui.impl.battle.death_cam.death_cam_ui_view.DeathCamHudViewModel.setShellDamageBurst (Runtime class dictionary)
- gui.impl.battle.death_cam.death_cam_ui_view.DeathCamHudViewModel — DECLARES_METHOD → gui.impl.battle.death_cam.death_cam_ui_view.DeathCamHudViewModel.setShellDamageEffective (Runtime class dictionary)
- gui.impl.battle.death_cam.death_cam_ui_view.DeathCamHudViewModel — DECLARES_METHOD → gui.impl.battle.death_cam.death_cam_ui_view.DeathCamHudViewModel.setShellDamageLossDistance (Runtime class dictionary)
- gui.impl.battle.death_cam.death_cam_ui_view.DeathCamHudViewModel — DECLARES_METHOD → gui.impl.battle.death_cam.death_cam_ui_view.DeathCamHudViewModel.setShellDamageLossProtectionHe (Runtime class dictionary)
- gui.impl.battle.death_cam.death_cam_ui_view.DeathCamHudViewModel — DECLARES_METHOD → gui.impl.battle.death_cam.death_cam_ui_view.DeathCamHudViewModel.setShellDamageLossProtectionSpallLiner (Runtime class dictionary)
- gui.impl.battle.death_cam.death_cam_ui_view.DeathCamHudViewModel — DECLARES_METHOD → gui.impl.battle.death_cam.death_cam_ui_view.DeathCamHudViewModel.setShellDamageRandomizationFactor (Runtime class dictionary)
- gui.impl.battle.death_cam.death_cam_ui_view.DeathCamHudViewModel — DECLARES_METHOD → gui.impl.battle.death_cam.death_cam_ui_view.DeathCamHudViewModel.setShellIcon (Runtime class dictionary)
- gui.impl.battle.death_cam.death_cam_ui_view.DeathCamHudViewModel — DECLARES_METHOD → gui.impl.battle.death_cam.death_cam_ui_view.DeathCamHudViewModel.setShellPenetrationBasic (Runtime class dictionary)
- gui.impl.battle.death_cam.death_cam_ui_view.DeathCamHudViewModel — DECLARES_METHOD → gui.impl.battle.death_cam.death_cam_ui_view.DeathCamHudViewModel.setShellPenetrationEffective (Runtime class dictionary)
- gui.impl.battle.death_cam.death_cam_ui_view.DeathCamHudViewModel — DECLARES_METHOD → gui.impl.battle.death_cam.death_cam_ui_view.DeathCamHudViewModel.setShellType (Runtime class dictionary)
- gui.impl.battle.death_cam.death_cam_ui_view.DeathCamHudViewModel — DECLARES_METHOD → gui.impl.battle.death_cam.death_cam_ui_view.DeathCamHudViewModel.setShellVelocityBasic (Runtime class dictionary)
- gui.impl.battle.death_cam.death_cam_ui_view.DeathCamHudViewModel — DECLARES_METHOD → gui.impl.battle.death_cam.death_cam_ui_view.DeathCamHudViewModel.setShootDistance (Runtime class dictionary)
- gui.impl.battle.death_cam.death_cam_ui_view.DeathCamHudViewModel — DECLARES_PROPERTY → gui.impl.battle.death_cam.death_cam_ui_view.DeathCamHudViewModel.hud (Runtime property descriptor)
- gui.impl.battle.death_cam.death_cam_ui_view.DeathCamHudViewModel — DECLARES_PROPERTY → gui.impl.battle.death_cam.death_cam_ui_view.DeathCamHudViewModel.marker (Runtime property descriptor)
- gui.impl.battle.death_cam.death_cam_ui_view.DeathCamHudViewModel — INHERITS → frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.battle.death_cam.death_cam_ui_view.DeathCamUIView — DECLARES_METHOD → gui.impl.battle.death_cam.death_cam_ui_view.DeathCamUIView._DeathCamUIView__barsVisibility (Runtime class dictionary)
- gui.impl.battle.death_cam.death_cam_ui_view.DeathCamUIView — DECLARES_METHOD → gui.impl.battle.death_cam.death_cam_ui_view.DeathCamUIView._DeathCamUIView__onKillCamStateChanged (Runtime class dictionary)
- gui.impl.battle.death_cam.death_cam_ui_view.DeathCamUIView — DECLARES_METHOD → gui.impl.battle.death_cam.death_cam_ui_view.DeathCamUIView._DeathCamUIView__onMarkerDisplayChanged (Runtime class dictionary)
- gui.impl.battle.death_cam.death_cam_ui_view.DeathCamUIView — DECLARES_METHOD → gui.impl.battle.death_cam.death_cam_ui_view.DeathCamUIView._DeathCamUIView__triggerFinalPhase (Runtime class dictionary)
- gui.impl.battle.death_cam.death_cam_ui_view.DeathCamUIView — DECLARES_METHOD → gui.impl.battle.death_cam.death_cam_ui_view.DeathCamUIView.finalize (Runtime class dictionary)
- gui.impl.battle.death_cam.death_cam_ui_view.DeathCamUIView — DECLARES_METHOD → gui.impl.battle.death_cam.death_cam_ui_view.DeathCamUIView.initialize (Runtime class dictionary)
- gui.impl.battle.death_cam.death_cam_ui_view.DeathCamUIView — DECLARES_METHOD → gui.impl.battle.death_cam.death_cam_ui_view.DeathCamUIView.resetDisplay (Runtime class dictionary)
- gui.impl.battle.death_cam.death_cam_ui_view.DeathCamUIView — DECLARES_METHOD → gui.impl.battle.death_cam.death_cam_ui_view.DeathCamUIView.startDisplayTimer (Runtime class dictionary)
- gui.impl.battle.death_cam.death_cam_ui_view.DeathCamUIView — DECLARES_METHOD → gui.impl.battle.death_cam.death_cam_ui_view.DeathCamUIView.updatePauseText (Runtime class dictionary)
- gui.impl.battle.death_cam.death_cam_ui_view.DeathCamUIView — DECLARES_METHOD → gui.impl.battle.death_cam.death_cam_ui_view.DeathCamUIView.updateTimerCallback (Runtime class dictionary)
- gui.impl.battle.death_cam.death_cam_ui_view.DeathCamUIView — DECLARES_PROPERTY → gui.impl.battle.death_cam.death_cam_ui_view.DeathCamUIView.viewModel (Runtime property descriptor)
- gui.impl.battle.death_cam.death_cam_ui_view.DeathCamUIView — INHERITS → frameworks.wulf.view.submodel_presenter.SubModelPresenter (Runtime class __bases__)
- gui.impl.battle.death_cam.death_cam_ui_view.IBattleSessionProvider — DECLARES_METHOD → gui.impl.battle.death_cam.death_cam_ui_view.IBattleSessionProvider.addArenaCtrl (Runtime class dictionary)
- gui.impl.battle.death_cam.death_cam_ui_view.IBattleSessionProvider — DECLARES_METHOD → gui.impl.battle.death_cam.death_cam_ui_view.IBattleSessionProvider.addHitDirection (Runtime class dictionary)
- gui.impl.battle.death_cam.death_cam_ui_view.IBattleSessionProvider — DECLARES_METHOD → gui.impl.battle.death_cam.death_cam_ui_view.IBattleSessionProvider.addViewComponent (Runtime class dictionary)
- gui.impl.battle.death_cam.death_cam_ui_view.IBattleSessionProvider — DECLARES_METHOD → gui.impl.battle.death_cam.death_cam_ui_view.IBattleSessionProvider.exit (Runtime class dictionary)
- gui.impl.battle.death_cam.death_cam_ui_view.IBattleSessionProvider — DECLARES_METHOD → gui.impl.battle.death_cam.death_cam_ui_view.IBattleSessionProvider.getArenaDP (Runtime class dictionary)
- gui.impl.battle.death_cam.death_cam_ui_view.IBattleSessionProvider — DECLARES_METHOD → gui.impl.battle.death_cam.death_cam_ui_view.IBattleSessionProvider.getCtx (Runtime class dictionary)
- gui.impl.battle.death_cam.death_cam_ui_view.IBattleSessionProvider — DECLARES_METHOD → gui.impl.battle.death_cam.death_cam_ui_view.IBattleSessionProvider.getExitResult (Runtime class dictionary)
- gui.impl.battle.death_cam.death_cam_ui_view.IBattleSessionProvider — DECLARES_METHOD → gui.impl.battle.death_cam.death_cam_ui_view.IBattleSessionProvider.handleContexChatCommand (Runtime class dictionary)
- gui.impl.battle.death_cam.death_cam_ui_view.IBattleSessionProvider — DECLARES_METHOD → gui.impl.battle.death_cam.death_cam_ui_view.IBattleSessionProvider.handleShortcutChatCommand (Runtime class dictionary)
- gui.impl.battle.death_cam.death_cam_ui_view.IBattleSessionProvider — DECLARES_METHOD → gui.impl.battle.death_cam.death_cam_ui_view.IBattleSessionProvider.invalidateVehicleState (Runtime class dictionary)
- gui.impl.battle.death_cam.death_cam_ui_view.IBattleSessionProvider — DECLARES_METHOD → gui.impl.battle.death_cam.death_cam_ui_view.IBattleSessionProvider.movingToRespawnBase (Runtime class dictionary)
- gui.impl.battle.death_cam.death_cam_ui_view.IBattleSessionProvider — DECLARES_METHOD → gui.impl.battle.death_cam.death_cam_ui_view.IBattleSessionProvider.registerViewComponents (Runtime class dictionary)
- gui.impl.battle.death_cam.death_cam_ui_view.IBattleSessionProvider — DECLARES_METHOD → gui.impl.battle.death_cam.death_cam_ui_view.IBattleSessionProvider.registerViewComponentsCtrl (Runtime class dictionary)
- gui.impl.battle.death_cam.death_cam_ui_view.IBattleSessionProvider — DECLARES_METHOD → gui.impl.battle.death_cam.death_cam_ui_view.IBattleSessionProvider.removeArenaCtrl (Runtime class dictionary)
- gui.impl.battle.death_cam.death_cam_ui_view.IBattleSessionProvider — DECLARES_METHOD → gui.impl.battle.death_cam.death_cam_ui_view.IBattleSessionProvider.removeViewComponent (Runtime class dictionary)
- gui.impl.battle.death_cam.death_cam_ui_view.IBattleSessionProvider — DECLARES_METHOD → gui.impl.battle.death_cam.death_cam_ui_view.IBattleSessionProvider.repairPointAction (Runtime class dictionary)
- gui.impl.battle.death_cam.death_cam_ui_view.IBattleSessionProvider — DECLARES_METHOD → gui.impl.battle.death_cam.death_cam_ui_view.IBattleSessionProvider.sendRequest (Runtime class dictionary)
- gui.impl.battle.death_cam.death_cam_ui_view.IBattleSessionProvider — DECLARES_METHOD → gui.impl.battle.death_cam.death_cam_ui_view.IBattleSessionProvider.setPlayerVehicle (Runtime class dictionary)
- gui.impl.battle.death_cam.death_cam_ui_view.IBattleSessionProvider — DECLARES_METHOD → gui.impl.battle.death_cam.death_cam_ui_view.IBattleSessionProvider.setVehicleHealth (Runtime class dictionary)
- gui.impl.battle.death_cam.death_cam_ui_view.IBattleSessionProvider — DECLARES_METHOD → gui.impl.battle.death_cam.death_cam_ui_view.IBattleSessionProvider.start (Runtime class dictionary)
- gui.impl.battle.death_cam.death_cam_ui_view.IBattleSessionProvider — DECLARES_METHOD → gui.impl.battle.death_cam.death_cam_ui_view.IBattleSessionProvider.startVehicleVisual (Runtime class dictionary)
- gui.impl.battle.death_cam.death_cam_ui_view.IBattleSessionProvider — DECLARES_METHOD → gui.impl.battle.death_cam.death_cam_ui_view.IBattleSessionProvider.stop (Runtime class dictionary)
- gui.impl.battle.death_cam.death_cam_ui_view.IBattleSessionProvider — DECLARES_METHOD → gui.impl.battle.death_cam.death_cam_ui_view.IBattleSessionProvider.stopVehicleVisual (Runtime class dictionary)
- gui.impl.battle.death_cam.death_cam_ui_view.IBattleSessionProvider — DECLARES_METHOD → gui.impl.battle.death_cam.death_cam_ui_view.IBattleSessionProvider.switchToPostmortem (Runtime class dictionary)
- gui.impl.battle.death_cam.death_cam_ui_view.IBattleSessionProvider — DECLARES_METHOD → gui.impl.battle.death_cam.death_cam_ui_view.IBattleSessionProvider.switchVehicle (Runtime class dictionary)
- gui.impl.battle.death_cam.death_cam_ui_view.IBattleSessionProvider — DECLARES_METHOD → gui.impl.battle.death_cam.death_cam_ui_view.IBattleSessionProvider.updateAvatarPrivateStats (Runtime class dictionary)
- gui.impl.battle.death_cam.death_cam_ui_view.IBattleSessionProvider — DECLARES_METHOD → gui.impl.battle.death_cam.death_cam_ui_view.IBattleSessionProvider.updateObservedVehicleData (Runtime class dictionary)
- gui.impl.battle.death_cam.death_cam_ui_view.IBattleSessionProvider — DECLARES_METHOD → gui.impl.battle.death_cam.death_cam_ui_view.IBattleSessionProvider.updateVehicleEffects (Runtime class dictionary)
- gui.impl.battle.death_cam.death_cam_ui_view.IBattleSessionProvider — DECLARES_METHOD → gui.impl.battle.death_cam.death_cam_ui_view.IBattleSessionProvider.updateVehicleQuickShellChanger (Runtime class dictionary)
- gui.impl.battle.death_cam.death_cam_ui_view.IBattleSessionProvider — DECLARES_PROPERTY → gui.impl.battle.death_cam.death_cam_ui_view.IBattleSessionProvider.arenaVisitor (Runtime property descriptor)
- gui.impl.battle.death_cam.death_cam_ui_view.IBattleSessionProvider — DECLARES_PROPERTY → gui.impl.battle.death_cam.death_cam_ui_view.IBattleSessionProvider.battleCache (Runtime property descriptor)
- gui.impl.battle.death_cam.death_cam_ui_view.IBattleSessionProvider — DECLARES_PROPERTY → gui.impl.battle.death_cam.death_cam_ui_view.IBattleSessionProvider.dynamic (Runtime property descriptor)
- gui.impl.battle.death_cam.death_cam_ui_view.IBattleSessionProvider — DECLARES_PROPERTY → gui.impl.battle.death_cam.death_cam_ui_view.IBattleSessionProvider.invitations (Runtime property descriptor)
- gui.impl.battle.death_cam.death_cam_ui_view.IBattleSessionProvider — DECLARES_PROPERTY → gui.impl.battle.death_cam.death_cam_ui_view.IBattleSessionProvider.isReplayPlaying (Runtime property descriptor)
- gui.impl.battle.death_cam.death_cam_ui_view.IBattleSessionProvider — DECLARES_PROPERTY → gui.impl.battle.death_cam.death_cam_ui_view.IBattleSessionProvider.shared (Runtime property descriptor)
- gui.impl.battle.death_cam.death_cam_ui_view.IBattleSessionProvider — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.battle.death_cam.death_cam_ui_view.ImpactMarkerData — DECLARES_METHOD → gui.impl.battle.death_cam.death_cam_ui_view.ImpactMarkerData._asdict (Runtime class dictionary)
- gui.impl.battle.death_cam.death_cam_ui_view.ImpactMarkerData — DECLARES_METHOD → gui.impl.battle.death_cam.death_cam_ui_view.ImpactMarkerData._make (Runtime class dictionary)
- gui.impl.battle.death_cam.death_cam_ui_view.ImpactMarkerData — DECLARES_METHOD → gui.impl.battle.death_cam.death_cam_ui_view.ImpactMarkerData._replace (Runtime class dictionary)
- gui.impl.battle.death_cam.death_cam_ui_view.ImpactMarkerData — DECLARES_PROPERTY → gui.impl.battle.death_cam.death_cam_ui_view.ImpactMarkerData.causeOfDeath (Runtime property descriptor)
- gui.impl.battle.death_cam.death_cam_ui_view.ImpactMarkerData — DECLARES_PROPERTY → gui.impl.battle.death_cam.death_cam_ui_view.ImpactMarkerData.impactType (Runtime property descriptor)
- gui.impl.battle.death_cam.death_cam_ui_view.ImpactMarkerData — DECLARES_PROPERTY → gui.impl.battle.death_cam.death_cam_ui_view.ImpactMarkerData.phaseDuration (Runtime property descriptor)
- gui.impl.battle.death_cam.death_cam_ui_view.ImpactMarkerData — DECLARES_PROPERTY → gui.impl.battle.death_cam.death_cam_ui_view.ImpactMarkerData.projectile (Runtime property descriptor)
- gui.impl.battle.death_cam.death_cam_ui_view.ImpactMarkerData — DECLARES_PROPERTY → gui.impl.battle.death_cam.death_cam_ui_view.ImpactMarkerData.relativeArmor (Runtime property descriptor)
- gui.impl.battle.death_cam.death_cam_ui_view.ImpactMarkerData — DECLARES_PROPERTY → gui.impl.battle.death_cam.death_cam_ui_view.ImpactMarkerData.victimIsNotSpotted (Runtime property descriptor)
- gui.impl.battle.death_cam.death_cam_ui_view.ImpactMarkerData — INHERITS → __builtin__.tuple (Runtime class __bases__)
- gui.impl.battle.death_cam.death_cam_ui_view.ImpactMode — INHERITS → enum.Enum (Runtime class __bases__)
- gui.impl.battle.death_cam.death_cam_ui_view.KillCamInfoMarkerType — INHERITS → enum.Enum (Runtime class __bases__)
- gui.impl.battle.death_cam.death_cam_ui_view.SubModelPresenter — DECLARES_METHOD → gui.impl.battle.death_cam.death_cam_ui_view.SubModelPresenter.clear (Runtime class dictionary)
- gui.impl.battle.death_cam.death_cam_ui_view.SubModelPresenter — DECLARES_METHOD → gui.impl.battle.death_cam.death_cam_ui_view.SubModelPresenter.createContextMenu (Runtime class dictionary)
- gui.impl.battle.death_cam.death_cam_ui_view.SubModelPresenter — DECLARES_METHOD → gui.impl.battle.death_cam.death_cam_ui_view.SubModelPresenter.createContextMenuContent (Runtime class dictionary)
- gui.impl.battle.death_cam.death_cam_ui_view.SubModelPresenter — DECLARES_METHOD → gui.impl.battle.death_cam.death_cam_ui_view.SubModelPresenter.createPopOver (Runtime class dictionary)
- gui.impl.battle.death_cam.death_cam_ui_view.SubModelPresenter — DECLARES_METHOD → gui.impl.battle.death_cam.death_cam_ui_view.SubModelPresenter.createPopOverContent (Runtime class dictionary)
- gui.impl.battle.death_cam.death_cam_ui_view.SubModelPresenter — DECLARES_METHOD → gui.impl.battle.death_cam.death_cam_ui_view.SubModelPresenter.createToolTip (Runtime class dictionary)
- gui.impl.battle.death_cam.death_cam_ui_view.SubModelPresenter — DECLARES_METHOD → gui.impl.battle.death_cam.death_cam_ui_view.SubModelPresenter.createToolTipContent (Runtime class dictionary)
- gui.impl.battle.death_cam.death_cam_ui_view.SubModelPresenter — DECLARES_METHOD → gui.impl.battle.death_cam.death_cam_ui_view.SubModelPresenter.finalize (Runtime class dictionary)
- gui.impl.battle.death_cam.death_cam_ui_view.SubModelPresenter — DECLARES_METHOD → gui.impl.battle.death_cam.death_cam_ui_view.SubModelPresenter.getParentWindow (Runtime class dictionary)
- gui.impl.battle.death_cam.death_cam_ui_view.SubModelPresenter — DECLARES_METHOD → gui.impl.battle.death_cam.death_cam_ui_view.SubModelPresenter.getViewModel (Runtime class dictionary)
- gui.impl.battle.death_cam.death_cam_ui_view.SubModelPresenter — DECLARES_METHOD → gui.impl.battle.death_cam.death_cam_ui_view.SubModelPresenter.initialize (Runtime class dictionary)
- gui.impl.battle.death_cam.death_cam_ui_view.SubModelPresenter — DECLARES_PROPERTY → gui.impl.battle.death_cam.death_cam_ui_view.SubModelPresenter.isLoaded (Runtime property descriptor)
- gui.impl.battle.death_cam.death_cam_ui_view.SubModelPresenter — DECLARES_PROPERTY → gui.impl.battle.death_cam.death_cam_ui_view.SubModelPresenter.parentView (Runtime property descriptor)
- gui.impl.battle.death_cam.death_cam_ui_view.SubModelPresenter — INHERITS → helpers.events_handler.EventsHandler (Runtime class __bases__)
- gui.impl.battle.death_cam.death_cam_ui_view — EXPOSES_RUNTIME_INSTANCE → BWLogging.BWLogger (Instance found in module global namespace)
- gui.impl.battle.death_cam.death_cam_ui_view — IMPORTS → helpers.dependency (Runtime module namespace reference)
- gui.impl.battle.death_cam.death_cam_ui_view — IMPORTS → logging (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-12T22:47:32Z | runtime_introspection | Read-only REPL inventory: 161 symbols and 160 relationships.
