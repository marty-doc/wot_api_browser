# gui.impl.battle.death_cam.marker_view runtime API

- Module: gui.impl.battle.death_cam.marker_view
- Status: runtime_inspected
- Last researched (UTC): 2026-12-12T22:47:32Z
- Symbols: 202
- Resources: 0

## Runtime symbols

### gui.impl.battle.death_cam.marker_view

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 40, 
  "attribute_names": [
    "BATTLE_LOG_MECHANIC_SHOT", 
    "BigWorld", 
    "CaliberRule", 
    "CallbackDelayer", 
    "DeathCamEvent", 
    "DeathCamHudViewModel", 
    "DeathCamMarkerView", 
    "DeathReason", 
    "DistanceMarkerData", 
    "GUI", 
    "GunMarkerData", 
    "IBattleSessionProvider", 
    "IGlobalListener", 
    "IMPACT_TYPES", 
    "ImpactMarkerData", 
    "ImpactMode", 
    "KillCamInfoMarkerType", 
    "Math", 
    "MechanicsEnum", 
    "Phase", 
    "ShellType", 
    "SubModelPresenter", 
    "_MODE_SHELL_ICON", 
    "_logger", 
    "absolute_import", 
    "dependency", 
    "division", 
    "hasShellPenetrationDistanceLoss", 
    "logging", 
    "math", 
    "round_py2_style", 
    "round_py2_style_int", 
    "typing", 
    "vehicles"
  ]
}

### gui.impl.battle.death_cam.marker_view.BATTLE_LOG_MECHANIC_SHOT

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 22, 
  "attribute_names": [
    "BUSTLE_FEED_ACTIVE", 
    "NOT_DEFINED", 
    "SHELL_SWITCHER_CHARGED", 
    "SHELL_SWITCHER_NOT_CHARGED", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.IntEnum"
  ]
}

### gui.impl.battle.death_cam.marker_view.CaliberRule

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "NONE", 
    "THREECALIBER", 
    "TWOCALIBER", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### gui.impl.battle.death_cam.marker_view.CallbackDelayer

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "_CallbackDelayer__funcWrapper", 
    "clearCallbacks", 
    "delayCallback", 
    "destroy", 
    "hasDelayedCallback", 
    "stopCallback"
  ], 
  "bases": [
    "helpers.CallbackDelayer.ICallbackDelayer"
  ]
}

### gui.impl.battle.death_cam.marker_view.CallbackDelayer._CallbackDelayer__funcWrapper

- Kind: method
- Signature: (self, func, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.death_cam.marker_view.CallbackDelayer"
}

### gui.impl.battle.death_cam.marker_view.CallbackDelayer.clearCallbacks

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.death_cam.marker_view.CallbackDelayer"
}

### gui.impl.battle.death_cam.marker_view.CallbackDelayer.delayCallback

- Kind: method
- Signature: (self, seconds, func, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.death_cam.marker_view.CallbackDelayer"
}

### gui.impl.battle.death_cam.marker_view.CallbackDelayer.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.death_cam.marker_view.CallbackDelayer"
}

### gui.impl.battle.death_cam.marker_view.CallbackDelayer.hasDelayedCallback

- Kind: method
- Signature: (self, func)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.death_cam.marker_view.CallbackDelayer"
}

### gui.impl.battle.death_cam.marker_view.CallbackDelayer.stopCallback

- Kind: method
- Signature: (self, func)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.death_cam.marker_view.CallbackDelayer"
}

### gui.impl.battle.death_cam.marker_view.DeathCamEvent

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

### gui.impl.battle.death_cam.marker_view.DeathCamHudViewModel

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

### gui.impl.battle.death_cam.marker_view.DeathCamHudViewModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.death_cam.marker_view.DeathCamHudViewModel"
}

### gui.impl.battle.death_cam.marker_view.DeathCamHudViewModel.getAngleFailure

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.death_cam.marker_view.DeathCamHudViewModel"
}

### gui.impl.battle.death_cam.marker_view.DeathCamHudViewModel.getAngleImpact

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.death_cam.marker_view.DeathCamHudViewModel"
}

### gui.impl.battle.death_cam.marker_view.DeathCamHudViewModel.getAngleRicochet

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.death_cam.marker_view.DeathCamHudViewModel"
}

### gui.impl.battle.death_cam.marker_view.DeathCamHudViewModel.getArmorNominal

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.death_cam.marker_view.DeathCamHudViewModel"
}

### gui.impl.battle.death_cam.marker_view.DeathCamHudViewModel.getArmorRelative

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.death_cam.marker_view.DeathCamHudViewModel"
}

### gui.impl.battle.death_cam.marker_view.DeathCamHudViewModel.getCaliberRule

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.death_cam.marker_view.DeathCamHudViewModel"
}

### gui.impl.battle.death_cam.marker_view.DeathCamHudViewModel.getDamageDistanceModifier

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.death_cam.marker_view.DeathCamHudViewModel"
}

### gui.impl.battle.death_cam.marker_view.DeathCamHudViewModel.getDeathReason

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.death_cam.marker_view.DeathCamHudViewModel"
}

### gui.impl.battle.death_cam.marker_view.DeathCamHudViewModel.getHasDistanceFalloff

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.death_cam.marker_view.DeathCamHudViewModel"
}

### gui.impl.battle.death_cam.marker_view.DeathCamHudViewModel.getHudType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.death_cam.marker_view.DeathCamHudViewModel"
}

### gui.impl.battle.death_cam.marker_view.DeathCamHudViewModel.getImpactMode

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.death_cam.marker_view.DeathCamHudViewModel"
}

### gui.impl.battle.death_cam.marker_view.DeathCamHudViewModel.getIsAdvanced

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.death_cam.marker_view.DeathCamHudViewModel"
}

### gui.impl.battle.death_cam.marker_view.DeathCamHudViewModel.getIsKillerUnspotted

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.death_cam.marker_view.DeathCamHudViewModel"
}

### gui.impl.battle.death_cam.marker_view.DeathCamHudViewModel.getIsMarkerVisible

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.death_cam.marker_view.DeathCamHudViewModel"
}

### gui.impl.battle.death_cam.marker_view.DeathCamHudViewModel.getIsSimplified

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.death_cam.marker_view.DeathCamHudViewModel"
}

### gui.impl.battle.death_cam.marker_view.DeathCamHudViewModel.getMarkerType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.death_cam.marker_view.DeathCamHudViewModel"
}

### gui.impl.battle.death_cam.marker_view.DeathCamHudViewModel.getModeShellIcon

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.death_cam.marker_view.DeathCamHudViewModel"
}

### gui.impl.battle.death_cam.marker_view.DeathCamHudViewModel.getPhase

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.death_cam.marker_view.DeathCamHudViewModel"
}

### gui.impl.battle.death_cam.marker_view.DeathCamHudViewModel.getPhaseDuration

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.death_cam.marker_view.DeathCamHudViewModel"
}

### gui.impl.battle.death_cam.marker_view.DeathCamHudViewModel.getPhaseTimePassed

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.death_cam.marker_view.DeathCamHudViewModel"
}

### gui.impl.battle.death_cam.marker_view.DeathCamHudViewModel.getShellArmorAngleGain

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.death_cam.marker_view.DeathCamHudViewModel"
}

### gui.impl.battle.death_cam.marker_view.DeathCamHudViewModel.getShellCaliber

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.death_cam.marker_view.DeathCamHudViewModel"
}

### gui.impl.battle.death_cam.marker_view.DeathCamHudViewModel.getShellDamageBasic

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.death_cam.marker_view.DeathCamHudViewModel"
}

### gui.impl.battle.death_cam.marker_view.DeathCamHudViewModel.getShellDamageBurst

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.death_cam.marker_view.DeathCamHudViewModel"
}

### gui.impl.battle.death_cam.marker_view.DeathCamHudViewModel.getShellDamageEffective

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.death_cam.marker_view.DeathCamHudViewModel"
}

### gui.impl.battle.death_cam.marker_view.DeathCamHudViewModel.getShellDamageLossDistance

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.death_cam.marker_view.DeathCamHudViewModel"
}

### gui.impl.battle.death_cam.marker_view.DeathCamHudViewModel.getShellDamageLossProtectionHe

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.death_cam.marker_view.DeathCamHudViewModel"
}

### gui.impl.battle.death_cam.marker_view.DeathCamHudViewModel.getShellDamageLossProtectionSpallLiner

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.death_cam.marker_view.DeathCamHudViewModel"
}

### gui.impl.battle.death_cam.marker_view.DeathCamHudViewModel.getShellDamageRandomizationFactor

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.death_cam.marker_view.DeathCamHudViewModel"
}

### gui.impl.battle.death_cam.marker_view.DeathCamHudViewModel.getShellIcon

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.death_cam.marker_view.DeathCamHudViewModel"
}

### gui.impl.battle.death_cam.marker_view.DeathCamHudViewModel.getShellPenetrationBasic

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.death_cam.marker_view.DeathCamHudViewModel"
}

### gui.impl.battle.death_cam.marker_view.DeathCamHudViewModel.getShellPenetrationEffective

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.death_cam.marker_view.DeathCamHudViewModel"
}

### gui.impl.battle.death_cam.marker_view.DeathCamHudViewModel.getShellType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.death_cam.marker_view.DeathCamHudViewModel"
}

### gui.impl.battle.death_cam.marker_view.DeathCamHudViewModel.getShellVelocityBasic

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.death_cam.marker_view.DeathCamHudViewModel"
}

### gui.impl.battle.death_cam.marker_view.DeathCamHudViewModel.getShootDistance

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.death_cam.marker_view.DeathCamHudViewModel"
}

### gui.impl.battle.death_cam.marker_view.DeathCamHudViewModel.hud

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.battle.death_cam.marker_view.DeathCamHudViewModel"
}

### gui.impl.battle.death_cam.marker_view.DeathCamHudViewModel.marker

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.battle.death_cam.marker_view.DeathCamHudViewModel"
}

### gui.impl.battle.death_cam.marker_view.DeathCamHudViewModel.setAngleFailure

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.death_cam.marker_view.DeathCamHudViewModel"
}

### gui.impl.battle.death_cam.marker_view.DeathCamHudViewModel.setAngleImpact

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.death_cam.marker_view.DeathCamHudViewModel"
}

### gui.impl.battle.death_cam.marker_view.DeathCamHudViewModel.setAngleRicochet

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.death_cam.marker_view.DeathCamHudViewModel"
}

### gui.impl.battle.death_cam.marker_view.DeathCamHudViewModel.setArmorNominal

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.death_cam.marker_view.DeathCamHudViewModel"
}

### gui.impl.battle.death_cam.marker_view.DeathCamHudViewModel.setArmorRelative

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.death_cam.marker_view.DeathCamHudViewModel"
}

### gui.impl.battle.death_cam.marker_view.DeathCamHudViewModel.setCaliberRule

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.death_cam.marker_view.DeathCamHudViewModel"
}

### gui.impl.battle.death_cam.marker_view.DeathCamHudViewModel.setDamageDistanceModifier

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.death_cam.marker_view.DeathCamHudViewModel"
}

### gui.impl.battle.death_cam.marker_view.DeathCamHudViewModel.setDeathReason

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.death_cam.marker_view.DeathCamHudViewModel"
}

### gui.impl.battle.death_cam.marker_view.DeathCamHudViewModel.setHasDistanceFalloff

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.death_cam.marker_view.DeathCamHudViewModel"
}

### gui.impl.battle.death_cam.marker_view.DeathCamHudViewModel.setImpactMode

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.death_cam.marker_view.DeathCamHudViewModel"
}

### gui.impl.battle.death_cam.marker_view.DeathCamHudViewModel.setIsAdvanced

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.death_cam.marker_view.DeathCamHudViewModel"
}

### gui.impl.battle.death_cam.marker_view.DeathCamHudViewModel.setIsKillerUnspotted

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.death_cam.marker_view.DeathCamHudViewModel"
}

### gui.impl.battle.death_cam.marker_view.DeathCamHudViewModel.setIsMarkerVisible

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.death_cam.marker_view.DeathCamHudViewModel"
}

### gui.impl.battle.death_cam.marker_view.DeathCamHudViewModel.setIsSimplified

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.death_cam.marker_view.DeathCamHudViewModel"
}

### gui.impl.battle.death_cam.marker_view.DeathCamHudViewModel.setModeShellIcon

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.death_cam.marker_view.DeathCamHudViewModel"
}

### gui.impl.battle.death_cam.marker_view.DeathCamHudViewModel.setPhase

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.death_cam.marker_view.DeathCamHudViewModel"
}

### gui.impl.battle.death_cam.marker_view.DeathCamHudViewModel.setPhaseDuration

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.death_cam.marker_view.DeathCamHudViewModel"
}

### gui.impl.battle.death_cam.marker_view.DeathCamHudViewModel.setPhaseTimePassed

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.death_cam.marker_view.DeathCamHudViewModel"
}

### gui.impl.battle.death_cam.marker_view.DeathCamHudViewModel.setShellArmorAngleGain

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.death_cam.marker_view.DeathCamHudViewModel"
}

### gui.impl.battle.death_cam.marker_view.DeathCamHudViewModel.setShellCaliber

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.death_cam.marker_view.DeathCamHudViewModel"
}

### gui.impl.battle.death_cam.marker_view.DeathCamHudViewModel.setShellDamageBasic

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.death_cam.marker_view.DeathCamHudViewModel"
}

### gui.impl.battle.death_cam.marker_view.DeathCamHudViewModel.setShellDamageBurst

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.death_cam.marker_view.DeathCamHudViewModel"
}

### gui.impl.battle.death_cam.marker_view.DeathCamHudViewModel.setShellDamageEffective

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.death_cam.marker_view.DeathCamHudViewModel"
}

### gui.impl.battle.death_cam.marker_view.DeathCamHudViewModel.setShellDamageLossDistance

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.death_cam.marker_view.DeathCamHudViewModel"
}

### gui.impl.battle.death_cam.marker_view.DeathCamHudViewModel.setShellDamageLossProtectionHe

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.death_cam.marker_view.DeathCamHudViewModel"
}

### gui.impl.battle.death_cam.marker_view.DeathCamHudViewModel.setShellDamageLossProtectionSpallLiner

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.death_cam.marker_view.DeathCamHudViewModel"
}

### gui.impl.battle.death_cam.marker_view.DeathCamHudViewModel.setShellDamageRandomizationFactor

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.death_cam.marker_view.DeathCamHudViewModel"
}

### gui.impl.battle.death_cam.marker_view.DeathCamHudViewModel.setShellIcon

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.death_cam.marker_view.DeathCamHudViewModel"
}

### gui.impl.battle.death_cam.marker_view.DeathCamHudViewModel.setShellPenetrationBasic

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.death_cam.marker_view.DeathCamHudViewModel"
}

### gui.impl.battle.death_cam.marker_view.DeathCamHudViewModel.setShellPenetrationEffective

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.death_cam.marker_view.DeathCamHudViewModel"
}

### gui.impl.battle.death_cam.marker_view.DeathCamHudViewModel.setShellType

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.death_cam.marker_view.DeathCamHudViewModel"
}

### gui.impl.battle.death_cam.marker_view.DeathCamHudViewModel.setShellVelocityBasic

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.death_cam.marker_view.DeathCamHudViewModel"
}

### gui.impl.battle.death_cam.marker_view.DeathCamHudViewModel.setShootDistance

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.death_cam.marker_view.DeathCamHudViewModel"
}

### gui.impl.battle.death_cam.marker_view.DeathCamMarkerView

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 34, 
  "attribute_names": [
    "_DeathCamMarkerView__DEATH_REASONS", 
    "_DeathCamMarkerView__IMPACT_MODES", 
    "_DeathCamMarkerView__addListeners", 
    "_DeathCamMarkerView__getCaliberMarkerPositions", 
    "_DeathCamMarkerView__getMechanicShotModeIcon", 
    "_DeathCamMarkerView__guiSessionProvider", 
    "_DeathCamMarkerView__hideMarker", 
    "_DeathCamMarkerView__initializeModel", 
    "_DeathCamMarkerView__isSimplifiedView", 
    "_DeathCamMarkerView__onKillCamStateChanged", 
    "_DeathCamMarkerView__onMarkerDisplayChanged", 
    "_DeathCamMarkerView__removeListeners", 
    "_DeathCamMarkerView__showDistanceMarker", 
    "_DeathCamMarkerView__showGunMarker", 
    "_DeathCamMarkerView__showImpactMarker", 
    "_DeathCamMarkerView__showMarker", 
    "_DeathCamMarkerView__updateDistanceMarkerModel", 
    "_DeathCamMarkerView__updateDistanceMarkerParameters", 
    "_DeathCamMarkerView__updateGunMarkerModel", 
    "_DeathCamMarkerView__updateGunMarkerParameters", 
    "_DeathCamMarkerView__updateImpactMarkerModel", 
    "_DeathCamMarkerView__updateImpactMarkerParameters", 
    "_DeathCamMarkerView__updateMarkerPosition", 
    "_DeathCamMarkerView__updateViewModelSettings", 
    "_HIDE_MARKERS_DURING_PAUSE", 
    "finalize", 
    "initialize", 
    "shellIconMap", 
    "viewModel"
  ], 
  "bases": [
    "frameworks.wulf.view.submodel_presenter.SubModelPresenter", 
    "gui.prb_control.entities.listener.IGlobalListener"
  ]
}

### gui.impl.battle.death_cam.marker_view.DeathCamMarkerView._DeathCamMarkerView__addListeners

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.death_cam.marker_view.DeathCamMarkerView"
}

### gui.impl.battle.death_cam.marker_view.DeathCamMarkerView._DeathCamMarkerView__getCaliberMarkerPositions

- Kind: method
- Signature: (self, markerData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.death_cam.marker_view.DeathCamMarkerView"
}

### gui.impl.battle.death_cam.marker_view.DeathCamMarkerView._DeathCamMarkerView__getMechanicShotModeIcon

- Kind: method
- Signature: (attackerMechanicInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.death_cam.marker_view.DeathCamMarkerView"
}

### gui.impl.battle.death_cam.marker_view.DeathCamMarkerView._DeathCamMarkerView__hideMarker

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.death_cam.marker_view.DeathCamMarkerView"
}

### gui.impl.battle.death_cam.marker_view.DeathCamMarkerView._DeathCamMarkerView__initializeModel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.death_cam.marker_view.DeathCamMarkerView"
}

### gui.impl.battle.death_cam.marker_view.DeathCamMarkerView._DeathCamMarkerView__isSimplifiedView

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.death_cam.marker_view.DeathCamMarkerView"
}

### gui.impl.battle.death_cam.marker_view.DeathCamMarkerView._DeathCamMarkerView__onKillCamStateChanged

- Kind: method
- Signature: (self, killCamState, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.death_cam.marker_view.DeathCamMarkerView"
}

### gui.impl.battle.death_cam.marker_view.DeathCamMarkerView._DeathCamMarkerView__onMarkerDisplayChanged

- Kind: method
- Signature: (self, markerType, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.death_cam.marker_view.DeathCamMarkerView"
}

### gui.impl.battle.death_cam.marker_view.DeathCamMarkerView._DeathCamMarkerView__removeListeners

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.death_cam.marker_view.DeathCamMarkerView"
}

### gui.impl.battle.death_cam.marker_view.DeathCamMarkerView._DeathCamMarkerView__showDistanceMarker

- Kind: method
- Signature: (self, distanceMarkerData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.death_cam.marker_view.DeathCamMarkerView"
}

### gui.impl.battle.death_cam.marker_view.DeathCamMarkerView._DeathCamMarkerView__showGunMarker

- Kind: method
- Signature: (self, gunMarkerData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.death_cam.marker_view.DeathCamMarkerView"
}

### gui.impl.battle.death_cam.marker_view.DeathCamMarkerView._DeathCamMarkerView__showImpactMarker

- Kind: method
- Signature: (self, impactMarkerData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.death_cam.marker_view.DeathCamMarkerView"
}

### gui.impl.battle.death_cam.marker_view.DeathCamMarkerView._DeathCamMarkerView__showMarker

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.death_cam.marker_view.DeathCamMarkerView"
}

### gui.impl.battle.death_cam.marker_view.DeathCamMarkerView._DeathCamMarkerView__updateDistanceMarkerModel

- Kind: method
- Signature: (self, distanceMarkerData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.death_cam.marker_view.DeathCamMarkerView"
}

### gui.impl.battle.death_cam.marker_view.DeathCamMarkerView._DeathCamMarkerView__updateDistanceMarkerParameters

- Kind: method
- Signature: (self, projectileData, shellType, isAttackerSpotted, attackerMechanicInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.death_cam.marker_view.DeathCamMarkerView"
}

### gui.impl.battle.death_cam.marker_view.DeathCamMarkerView._DeathCamMarkerView__updateGunMarkerModel

- Kind: method
- Signature: (self, phaseDuration, projectileData, shellType, attackerMechanicInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.death_cam.marker_view.DeathCamMarkerView"
}

### gui.impl.battle.death_cam.marker_view.DeathCamMarkerView._DeathCamMarkerView__updateGunMarkerParameters

- Kind: method
- Signature: (self, projectileData, shellType, attackerMechanicInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.death_cam.marker_view.DeathCamMarkerView"
}

### gui.impl.battle.death_cam.marker_view.DeathCamMarkerView._DeathCamMarkerView__updateImpactMarkerModel

- Kind: method
- Signature: (self, phaseDuration, projectileData, relativeArmor, shellKind, causeOfDeath)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.death_cam.marker_view.DeathCamMarkerView"
}

### gui.impl.battle.death_cam.marker_view.DeathCamMarkerView._DeathCamMarkerView__updateImpactMarkerParameters

- Kind: method
- Signature: (self, projectileData, relativeArmor, shellKind, causeOfDeath)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.death_cam.marker_view.DeathCamMarkerView"
}

### gui.impl.battle.death_cam.marker_view.DeathCamMarkerView._DeathCamMarkerView__updateMarkerPosition

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.death_cam.marker_view.DeathCamMarkerView"
}

### gui.impl.battle.death_cam.marker_view.DeathCamMarkerView._DeathCamMarkerView__updateViewModelSettings

- Kind: method
- Signature: (self, phase, phaseTimePassed, phaseDuration, isVisible)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.death_cam.marker_view.DeathCamMarkerView"
}

### gui.impl.battle.death_cam.marker_view.DeathCamMarkerView.finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.death_cam.marker_view.DeathCamMarkerView"
}

### gui.impl.battle.death_cam.marker_view.DeathCamMarkerView.initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.death_cam.marker_view.DeathCamMarkerView"
}

### gui.impl.battle.death_cam.marker_view.DeathCamMarkerView.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.battle.death_cam.marker_view.DeathCamMarkerView"
}

### gui.impl.battle.death_cam.marker_view.DeathReason

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 15, 
  "attribute_names": [
    "CREW", 
    "DETONATION", 
    "HP", 
    "IGNITION", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### gui.impl.battle.death_cam.marker_view.DistanceMarkerData

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

DistanceMarkerData(projectile, phaseDuration, impactPoint, isAttackerSpotted, mechanicsInfo)

Attributes JSON:
{
  "attribute_count": 17, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "impactPoint", 
    "isAttackerSpotted", 
    "mechanicsInfo", 
    "phaseDuration", 
    "projectile"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

### gui.impl.battle.death_cam.marker_view.DistanceMarkerData._asdict

- Kind: method
- Signature: (t)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.death_cam.marker_view.DistanceMarkerData"
}

### gui.impl.battle.death_cam.marker_view.DistanceMarkerData._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new DistanceMarkerData object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "gui.impl.battle.death_cam.marker_view.DistanceMarkerData"
}

### gui.impl.battle.death_cam.marker_view.DistanceMarkerData._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new DistanceMarkerData object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "gui.impl.battle.death_cam.marker_view.DistanceMarkerData"
}

### gui.impl.battle.death_cam.marker_view.DistanceMarkerData.impactPoint

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 2

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.battle.death_cam.marker_view.DistanceMarkerData"
}

### gui.impl.battle.death_cam.marker_view.DistanceMarkerData.isAttackerSpotted

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 3

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.battle.death_cam.marker_view.DistanceMarkerData"
}

### gui.impl.battle.death_cam.marker_view.DistanceMarkerData.mechanicsInfo

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 4

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.battle.death_cam.marker_view.DistanceMarkerData"
}

### gui.impl.battle.death_cam.marker_view.DistanceMarkerData.phaseDuration

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 1

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.battle.death_cam.marker_view.DistanceMarkerData"
}

### gui.impl.battle.death_cam.marker_view.DistanceMarkerData.projectile

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 0

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.battle.death_cam.marker_view.DistanceMarkerData"
}

### gui.impl.battle.death_cam.marker_view.GunMarkerData

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

GunMarkerData(projectile, phaseDuration, simulatedKillerGunInfo, projectileOrigin, mechanicsInfo)

Attributes JSON:
{
  "attribute_count": 17, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "mechanicsInfo", 
    "phaseDuration", 
    "projectile", 
    "projectileOrigin", 
    "simulatedKillerGunInfo"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

### gui.impl.battle.death_cam.marker_view.GunMarkerData._asdict

- Kind: method
- Signature: (t)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.death_cam.marker_view.GunMarkerData"
}

### gui.impl.battle.death_cam.marker_view.GunMarkerData._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new GunMarkerData object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "gui.impl.battle.death_cam.marker_view.GunMarkerData"
}

### gui.impl.battle.death_cam.marker_view.GunMarkerData._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new GunMarkerData object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "gui.impl.battle.death_cam.marker_view.GunMarkerData"
}

### gui.impl.battle.death_cam.marker_view.GunMarkerData.mechanicsInfo

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 4

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.battle.death_cam.marker_view.GunMarkerData"
}

### gui.impl.battle.death_cam.marker_view.GunMarkerData.phaseDuration

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 1

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.battle.death_cam.marker_view.GunMarkerData"
}

### gui.impl.battle.death_cam.marker_view.GunMarkerData.projectile

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 0

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.battle.death_cam.marker_view.GunMarkerData"
}

### gui.impl.battle.death_cam.marker_view.GunMarkerData.projectileOrigin

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 3

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.battle.death_cam.marker_view.GunMarkerData"
}

### gui.impl.battle.death_cam.marker_view.GunMarkerData.simulatedKillerGunInfo

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 2

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.battle.death_cam.marker_view.GunMarkerData"
}

### gui.impl.battle.death_cam.marker_view.IBattleSessionProvider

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

### gui.impl.battle.death_cam.marker_view.IBattleSessionProvider.addArenaCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.death_cam.marker_view.IBattleSessionProvider"
}

### gui.impl.battle.death_cam.marker_view.IBattleSessionProvider.addHitDirection

- Kind: method
- Signature: (self, hitDirYaw, attackerID, damage, isBlocked, critFlags, isHighExplosive, damagedID, attackReasonID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.death_cam.marker_view.IBattleSessionProvider"
}

### gui.impl.battle.death_cam.marker_view.IBattleSessionProvider.addViewComponent

- Kind: method
- Signature: (self, componentID, component, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.death_cam.marker_view.IBattleSessionProvider"
}

### gui.impl.battle.death_cam.marker_view.IBattleSessionProvider.arenaVisitor

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.battle.death_cam.marker_view.IBattleSessionProvider"
}

### gui.impl.battle.death_cam.marker_view.IBattleSessionProvider.battleCache

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.battle.death_cam.marker_view.IBattleSessionProvider"
}

### gui.impl.battle.death_cam.marker_view.IBattleSessionProvider.dynamic

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.battle.death_cam.marker_view.IBattleSessionProvider"
}

### gui.impl.battle.death_cam.marker_view.IBattleSessionProvider.exit

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.death_cam.marker_view.IBattleSessionProvider"
}

### gui.impl.battle.death_cam.marker_view.IBattleSessionProvider.getArenaDP

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.death_cam.marker_view.IBattleSessionProvider"
}

### gui.impl.battle.death_cam.marker_view.IBattleSessionProvider.getCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.death_cam.marker_view.IBattleSessionProvider"
}

### gui.impl.battle.death_cam.marker_view.IBattleSessionProvider.getExitResult

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.death_cam.marker_view.IBattleSessionProvider"
}

### gui.impl.battle.death_cam.marker_view.IBattleSessionProvider.handleContexChatCommand

- Kind: method
- Signature: (self, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.death_cam.marker_view.IBattleSessionProvider"
}

### gui.impl.battle.death_cam.marker_view.IBattleSessionProvider.handleShortcutChatCommand

- Kind: method
- Signature: (self, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.death_cam.marker_view.IBattleSessionProvider"
}

### gui.impl.battle.death_cam.marker_view.IBattleSessionProvider.invalidateVehicleState

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.death_cam.marker_view.IBattleSessionProvider"
}

### gui.impl.battle.death_cam.marker_view.IBattleSessionProvider.invitations

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.battle.death_cam.marker_view.IBattleSessionProvider"
}

### gui.impl.battle.death_cam.marker_view.IBattleSessionProvider.isReplayPlaying

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.battle.death_cam.marker_view.IBattleSessionProvider"
}

### gui.impl.battle.death_cam.marker_view.IBattleSessionProvider.movingToRespawnBase

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.death_cam.marker_view.IBattleSessionProvider"
}

### gui.impl.battle.death_cam.marker_view.IBattleSessionProvider.registerViewComponents

- Kind: method
- Signature: (self, *data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.death_cam.marker_view.IBattleSessionProvider"
}

### gui.impl.battle.death_cam.marker_view.IBattleSessionProvider.registerViewComponentsCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.death_cam.marker_view.IBattleSessionProvider"
}

### gui.impl.battle.death_cam.marker_view.IBattleSessionProvider.removeArenaCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.death_cam.marker_view.IBattleSessionProvider"
}

### gui.impl.battle.death_cam.marker_view.IBattleSessionProvider.removeViewComponent

- Kind: method
- Signature: (self, componentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.death_cam.marker_view.IBattleSessionProvider"
}

### gui.impl.battle.death_cam.marker_view.IBattleSessionProvider.repairPointAction

- Kind: method
- Signature: (self, repairPointIndex, action, nextActionTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.death_cam.marker_view.IBattleSessionProvider"
}

### gui.impl.battle.death_cam.marker_view.IBattleSessionProvider.sendRequest

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.death_cam.marker_view.IBattleSessionProvider"
}

### gui.impl.battle.death_cam.marker_view.IBattleSessionProvider.setPlayerVehicle

- Kind: method
- Signature: (self, vID, vDesc)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.death_cam.marker_view.IBattleSessionProvider"
}

### gui.impl.battle.death_cam.marker_view.IBattleSessionProvider.setVehicleHealth

- Kind: method
- Signature: (self, isPlayerVehicle, vehicleID, newHealth, attackerID, attackReasonID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.death_cam.marker_view.IBattleSessionProvider"
}

### gui.impl.battle.death_cam.marker_view.IBattleSessionProvider.shared

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.battle.death_cam.marker_view.IBattleSessionProvider"
}

### gui.impl.battle.death_cam.marker_view.IBattleSessionProvider.start

- Kind: method
- Signature: (self, setup)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.death_cam.marker_view.IBattleSessionProvider"
}

### gui.impl.battle.death_cam.marker_view.IBattleSessionProvider.startVehicleVisual

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.death_cam.marker_view.IBattleSessionProvider"
}

### gui.impl.battle.death_cam.marker_view.IBattleSessionProvider.stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.death_cam.marker_view.IBattleSessionProvider"
}

### gui.impl.battle.death_cam.marker_view.IBattleSessionProvider.stopVehicleVisual

- Kind: method
- Signature: (self, vehicleID, isPlayerVehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.death_cam.marker_view.IBattleSessionProvider"
}

### gui.impl.battle.death_cam.marker_view.IBattleSessionProvider.switchToPostmortem

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.death_cam.marker_view.IBattleSessionProvider"
}

### gui.impl.battle.death_cam.marker_view.IBattleSessionProvider.switchVehicle

- Kind: method
- Signature: (self, vehicleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.death_cam.marker_view.IBattleSessionProvider"
}

### gui.impl.battle.death_cam.marker_view.IBattleSessionProvider.updateAvatarPrivateStats

- Kind: method
- Signature: (self, stats)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.death_cam.marker_view.IBattleSessionProvider"
}

### gui.impl.battle.death_cam.marker_view.IBattleSessionProvider.updateObservedVehicleData

- Kind: method
- Signature: (self, vID, extraData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.death_cam.marker_view.IBattleSessionProvider"
}

### gui.impl.battle.death_cam.marker_view.IBattleSessionProvider.updateVehicleEffects

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.death_cam.marker_view.IBattleSessionProvider"
}

### gui.impl.battle.death_cam.marker_view.IBattleSessionProvider.updateVehicleQuickShellChanger

- Kind: method
- Signature: (self, isActive)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.death_cam.marker_view.IBattleSessionProvider"
}

### gui.impl.battle.death_cam.marker_view.IGlobalListener

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "onPrbEntitySwitched", 
    "onPrbEntitySwitching", 
    "startGlobalListening", 
    "stopGlobalListening"
  ], 
  "bases": [
    "gui.prb_control.entities.base.legacy.listener.ILegacyListener", 
    "gui.prb_control.entities.base.unit.listener.IUnitListener", 
    "gui.prb_control.entities.base.pre_queue.listener.IPreQueueListener", 
    "gui.prb_control.entities.base.unit.listener.IStrongholdListener", 
    "gui.prb_control.entities.base.listener.IPrbListener"
  ]
}

### gui.impl.battle.death_cam.marker_view.IGlobalListener.onPrbEntitySwitched

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.death_cam.marker_view.IGlobalListener"
}

### gui.impl.battle.death_cam.marker_view.IGlobalListener.onPrbEntitySwitching

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.death_cam.marker_view.IGlobalListener"
}

### gui.impl.battle.death_cam.marker_view.IGlobalListener.startGlobalListening

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.death_cam.marker_view.IGlobalListener"
}

### gui.impl.battle.death_cam.marker_view.IGlobalListener.stopGlobalListening

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.death_cam.marker_view.IGlobalListener"
}

### gui.impl.battle.death_cam.marker_view.IMPACT_TYPES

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

### gui.impl.battle.death_cam.marker_view.ImpactMarkerData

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

### gui.impl.battle.death_cam.marker_view.ImpactMarkerData._asdict

- Kind: method
- Signature: (t)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.death_cam.marker_view.ImpactMarkerData"
}

### gui.impl.battle.death_cam.marker_view.ImpactMarkerData._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new ImpactMarkerData object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "gui.impl.battle.death_cam.marker_view.ImpactMarkerData"
}

### gui.impl.battle.death_cam.marker_view.ImpactMarkerData._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new ImpactMarkerData object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "gui.impl.battle.death_cam.marker_view.ImpactMarkerData"
}

### gui.impl.battle.death_cam.marker_view.ImpactMarkerData.causeOfDeath

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 5

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.battle.death_cam.marker_view.ImpactMarkerData"
}

### gui.impl.battle.death_cam.marker_view.ImpactMarkerData.impactType

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 2

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.battle.death_cam.marker_view.ImpactMarkerData"
}

### gui.impl.battle.death_cam.marker_view.ImpactMarkerData.phaseDuration

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 1

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.battle.death_cam.marker_view.ImpactMarkerData"
}

### gui.impl.battle.death_cam.marker_view.ImpactMarkerData.projectile

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 0

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.battle.death_cam.marker_view.ImpactMarkerData"
}

### gui.impl.battle.death_cam.marker_view.ImpactMarkerData.relativeArmor

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 4

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.battle.death_cam.marker_view.ImpactMarkerData"
}

### gui.impl.battle.death_cam.marker_view.ImpactMarkerData.victimIsNotSpotted

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 3

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.battle.death_cam.marker_view.ImpactMarkerData"
}

### gui.impl.battle.death_cam.marker_view.ImpactMode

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

### gui.impl.battle.death_cam.marker_view.KillCamInfoMarkerType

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

### gui.impl.battle.death_cam.marker_view.MechanicsEnum

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 55, 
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
    "TRACK_WITHIN_TRACK", 
    "TURBOSHAFT_ENGINE", 
    "TWIN_GUN", 
    "UNKNOWN", 
    "WHEELED_DASH", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### gui.impl.battle.death_cam.marker_view.Phase

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "IMPACT", 
    "KILLER", 
    "TRAJECTORY", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### gui.impl.battle.death_cam.marker_view.ShellType

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 23, 
  "attribute_names": [
    "ARMORPIERCING", 
    "ARMORPIERCINGCR", 
    "ARMORPIERCINGCRPREMIUM", 
    "ARMORPIERCINGPREMIUM", 
    "HIGHEXPLOSIVE", 
    "HIGHEXPLOSIVEMODERN", 
    "HIGHEXPLOSIVEMODERNPREMIUM", 
    "HIGHEXPLOSIVEPREMIUM", 
    "HIGHEXPLOSIVESPG", 
    "HIGHEXPLOSIVESPGSTUN", 
    "HOLLOWCHARGE", 
    "HOLLOWCHARGEPREMIUM", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### gui.impl.battle.death_cam.marker_view.SubModelPresenter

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

### gui.impl.battle.death_cam.marker_view.SubModelPresenter.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.death_cam.marker_view.SubModelPresenter"
}

### gui.impl.battle.death_cam.marker_view.SubModelPresenter.createContextMenu

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.death_cam.marker_view.SubModelPresenter"
}

### gui.impl.battle.death_cam.marker_view.SubModelPresenter.createContextMenuContent

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.death_cam.marker_view.SubModelPresenter"
}

### gui.impl.battle.death_cam.marker_view.SubModelPresenter.createPopOver

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.death_cam.marker_view.SubModelPresenter"
}

### gui.impl.battle.death_cam.marker_view.SubModelPresenter.createPopOverContent

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.death_cam.marker_view.SubModelPresenter"
}

### gui.impl.battle.death_cam.marker_view.SubModelPresenter.createToolTip

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.death_cam.marker_view.SubModelPresenter"
}

### gui.impl.battle.death_cam.marker_view.SubModelPresenter.createToolTipContent

- Kind: method
- Signature: (self, event, contentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.death_cam.marker_view.SubModelPresenter"
}

### gui.impl.battle.death_cam.marker_view.SubModelPresenter.finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.death_cam.marker_view.SubModelPresenter"
}

### gui.impl.battle.death_cam.marker_view.SubModelPresenter.getParentWindow

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.death_cam.marker_view.SubModelPresenter"
}

### gui.impl.battle.death_cam.marker_view.SubModelPresenter.getViewModel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.death_cam.marker_view.SubModelPresenter"
}

### gui.impl.battle.death_cam.marker_view.SubModelPresenter.initialize

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.death_cam.marker_view.SubModelPresenter"
}

### gui.impl.battle.death_cam.marker_view.SubModelPresenter.isLoaded

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.battle.death_cam.marker_view.SubModelPresenter"
}

### gui.impl.battle.death_cam.marker_view.SubModelPresenter.parentView

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.battle.death_cam.marker_view.SubModelPresenter"
}

### gui.impl.battle.death_cam.marker_view._logger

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

### gui.impl.battle.death_cam.marker_view.hasShellPenetrationDistanceLoss

- Kind: function
- Signature: (shellType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.impl.battle.death_cam.marker_view.round_py2_style

- Kind: function
- Signature: (number)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.impl.battle.death_cam.marker_view.round_py2_style_int

- Kind: function
- Signature: (number)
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

- gui.impl.battle.death_cam.marker_view.BATTLE_LOG_MECHANIC_SHOT — INHERITS → enum.IntEnum (Runtime class __bases__)
- gui.impl.battle.death_cam.marker_view.CaliberRule — INHERITS → enum.Enum (Runtime class __bases__)
- gui.impl.battle.death_cam.marker_view.CallbackDelayer — DECLARES_METHOD → gui.impl.battle.death_cam.marker_view.CallbackDelayer._CallbackDelayer__funcWrapper (Runtime class dictionary)
- gui.impl.battle.death_cam.marker_view.CallbackDelayer — DECLARES_METHOD → gui.impl.battle.death_cam.marker_view.CallbackDelayer.clearCallbacks (Runtime class dictionary)
- gui.impl.battle.death_cam.marker_view.CallbackDelayer — DECLARES_METHOD → gui.impl.battle.death_cam.marker_view.CallbackDelayer.delayCallback (Runtime class dictionary)
- gui.impl.battle.death_cam.marker_view.CallbackDelayer — DECLARES_METHOD → gui.impl.battle.death_cam.marker_view.CallbackDelayer.destroy (Runtime class dictionary)
- gui.impl.battle.death_cam.marker_view.CallbackDelayer — DECLARES_METHOD → gui.impl.battle.death_cam.marker_view.CallbackDelayer.hasDelayedCallback (Runtime class dictionary)
- gui.impl.battle.death_cam.marker_view.CallbackDelayer — DECLARES_METHOD → gui.impl.battle.death_cam.marker_view.CallbackDelayer.stopCallback (Runtime class dictionary)
- gui.impl.battle.death_cam.marker_view.CallbackDelayer — INHERITS → helpers.CallbackDelayer.ICallbackDelayer (Runtime class __bases__)
- gui.impl.battle.death_cam.marker_view.DeathCamEvent — INHERITS → gui.shared.events.HasCtxEvent (Runtime class __bases__)
- gui.impl.battle.death_cam.marker_view.DeathCamHudViewModel — DECLARES_METHOD → gui.impl.battle.death_cam.marker_view.DeathCamHudViewModel._initialize (Runtime class dictionary)
- gui.impl.battle.death_cam.marker_view.DeathCamHudViewModel — DECLARES_METHOD → gui.impl.battle.death_cam.marker_view.DeathCamHudViewModel.getAngleFailure (Runtime class dictionary)
- gui.impl.battle.death_cam.marker_view.DeathCamHudViewModel — DECLARES_METHOD → gui.impl.battle.death_cam.marker_view.DeathCamHudViewModel.getAngleImpact (Runtime class dictionary)
- gui.impl.battle.death_cam.marker_view.DeathCamHudViewModel — DECLARES_METHOD → gui.impl.battle.death_cam.marker_view.DeathCamHudViewModel.getAngleRicochet (Runtime class dictionary)
- gui.impl.battle.death_cam.marker_view.DeathCamHudViewModel — DECLARES_METHOD → gui.impl.battle.death_cam.marker_view.DeathCamHudViewModel.getArmorNominal (Runtime class dictionary)
- gui.impl.battle.death_cam.marker_view.DeathCamHudViewModel — DECLARES_METHOD → gui.impl.battle.death_cam.marker_view.DeathCamHudViewModel.getArmorRelative (Runtime class dictionary)
- gui.impl.battle.death_cam.marker_view.DeathCamHudViewModel — DECLARES_METHOD → gui.impl.battle.death_cam.marker_view.DeathCamHudViewModel.getCaliberRule (Runtime class dictionary)
- gui.impl.battle.death_cam.marker_view.DeathCamHudViewModel — DECLARES_METHOD → gui.impl.battle.death_cam.marker_view.DeathCamHudViewModel.getDamageDistanceModifier (Runtime class dictionary)
- gui.impl.battle.death_cam.marker_view.DeathCamHudViewModel — DECLARES_METHOD → gui.impl.battle.death_cam.marker_view.DeathCamHudViewModel.getDeathReason (Runtime class dictionary)
- gui.impl.battle.death_cam.marker_view.DeathCamHudViewModel — DECLARES_METHOD → gui.impl.battle.death_cam.marker_view.DeathCamHudViewModel.getHasDistanceFalloff (Runtime class dictionary)
- gui.impl.battle.death_cam.marker_view.DeathCamHudViewModel — DECLARES_METHOD → gui.impl.battle.death_cam.marker_view.DeathCamHudViewModel.getHudType (Runtime class dictionary)
- gui.impl.battle.death_cam.marker_view.DeathCamHudViewModel — DECLARES_METHOD → gui.impl.battle.death_cam.marker_view.DeathCamHudViewModel.getImpactMode (Runtime class dictionary)
- gui.impl.battle.death_cam.marker_view.DeathCamHudViewModel — DECLARES_METHOD → gui.impl.battle.death_cam.marker_view.DeathCamHudViewModel.getIsAdvanced (Runtime class dictionary)
- gui.impl.battle.death_cam.marker_view.DeathCamHudViewModel — DECLARES_METHOD → gui.impl.battle.death_cam.marker_view.DeathCamHudViewModel.getIsKillerUnspotted (Runtime class dictionary)
- gui.impl.battle.death_cam.marker_view.DeathCamHudViewModel — DECLARES_METHOD → gui.impl.battle.death_cam.marker_view.DeathCamHudViewModel.getIsMarkerVisible (Runtime class dictionary)
- gui.impl.battle.death_cam.marker_view.DeathCamHudViewModel — DECLARES_METHOD → gui.impl.battle.death_cam.marker_view.DeathCamHudViewModel.getIsSimplified (Runtime class dictionary)
- gui.impl.battle.death_cam.marker_view.DeathCamHudViewModel — DECLARES_METHOD → gui.impl.battle.death_cam.marker_view.DeathCamHudViewModel.getMarkerType (Runtime class dictionary)
- gui.impl.battle.death_cam.marker_view.DeathCamHudViewModel — DECLARES_METHOD → gui.impl.battle.death_cam.marker_view.DeathCamHudViewModel.getModeShellIcon (Runtime class dictionary)
- gui.impl.battle.death_cam.marker_view.DeathCamHudViewModel — DECLARES_METHOD → gui.impl.battle.death_cam.marker_view.DeathCamHudViewModel.getPhase (Runtime class dictionary)
- gui.impl.battle.death_cam.marker_view.DeathCamHudViewModel — DECLARES_METHOD → gui.impl.battle.death_cam.marker_view.DeathCamHudViewModel.getPhaseDuration (Runtime class dictionary)
- gui.impl.battle.death_cam.marker_view.DeathCamHudViewModel — DECLARES_METHOD → gui.impl.battle.death_cam.marker_view.DeathCamHudViewModel.getPhaseTimePassed (Runtime class dictionary)
- gui.impl.battle.death_cam.marker_view.DeathCamHudViewModel — DECLARES_METHOD → gui.impl.battle.death_cam.marker_view.DeathCamHudViewModel.getShellArmorAngleGain (Runtime class dictionary)
- gui.impl.battle.death_cam.marker_view.DeathCamHudViewModel — DECLARES_METHOD → gui.impl.battle.death_cam.marker_view.DeathCamHudViewModel.getShellCaliber (Runtime class dictionary)
- gui.impl.battle.death_cam.marker_view.DeathCamHudViewModel — DECLARES_METHOD → gui.impl.battle.death_cam.marker_view.DeathCamHudViewModel.getShellDamageBasic (Runtime class dictionary)
- gui.impl.battle.death_cam.marker_view.DeathCamHudViewModel — DECLARES_METHOD → gui.impl.battle.death_cam.marker_view.DeathCamHudViewModel.getShellDamageBurst (Runtime class dictionary)
- gui.impl.battle.death_cam.marker_view.DeathCamHudViewModel — DECLARES_METHOD → gui.impl.battle.death_cam.marker_view.DeathCamHudViewModel.getShellDamageEffective (Runtime class dictionary)
- gui.impl.battle.death_cam.marker_view.DeathCamHudViewModel — DECLARES_METHOD → gui.impl.battle.death_cam.marker_view.DeathCamHudViewModel.getShellDamageLossDistance (Runtime class dictionary)
- gui.impl.battle.death_cam.marker_view.DeathCamHudViewModel — DECLARES_METHOD → gui.impl.battle.death_cam.marker_view.DeathCamHudViewModel.getShellDamageLossProtectionHe (Runtime class dictionary)
- gui.impl.battle.death_cam.marker_view.DeathCamHudViewModel — DECLARES_METHOD → gui.impl.battle.death_cam.marker_view.DeathCamHudViewModel.getShellDamageLossProtectionSpallLiner (Runtime class dictionary)
- gui.impl.battle.death_cam.marker_view.DeathCamHudViewModel — DECLARES_METHOD → gui.impl.battle.death_cam.marker_view.DeathCamHudViewModel.getShellDamageRandomizationFactor (Runtime class dictionary)
- gui.impl.battle.death_cam.marker_view.DeathCamHudViewModel — DECLARES_METHOD → gui.impl.battle.death_cam.marker_view.DeathCamHudViewModel.getShellIcon (Runtime class dictionary)
- gui.impl.battle.death_cam.marker_view.DeathCamHudViewModel — DECLARES_METHOD → gui.impl.battle.death_cam.marker_view.DeathCamHudViewModel.getShellPenetrationBasic (Runtime class dictionary)
- gui.impl.battle.death_cam.marker_view.DeathCamHudViewModel — DECLARES_METHOD → gui.impl.battle.death_cam.marker_view.DeathCamHudViewModel.getShellPenetrationEffective (Runtime class dictionary)
- gui.impl.battle.death_cam.marker_view.DeathCamHudViewModel — DECLARES_METHOD → gui.impl.battle.death_cam.marker_view.DeathCamHudViewModel.getShellType (Runtime class dictionary)
- gui.impl.battle.death_cam.marker_view.DeathCamHudViewModel — DECLARES_METHOD → gui.impl.battle.death_cam.marker_view.DeathCamHudViewModel.getShellVelocityBasic (Runtime class dictionary)
- gui.impl.battle.death_cam.marker_view.DeathCamHudViewModel — DECLARES_METHOD → gui.impl.battle.death_cam.marker_view.DeathCamHudViewModel.getShootDistance (Runtime class dictionary)
- gui.impl.battle.death_cam.marker_view.DeathCamHudViewModel — DECLARES_METHOD → gui.impl.battle.death_cam.marker_view.DeathCamHudViewModel.setAngleFailure (Runtime class dictionary)
- gui.impl.battle.death_cam.marker_view.DeathCamHudViewModel — DECLARES_METHOD → gui.impl.battle.death_cam.marker_view.DeathCamHudViewModel.setAngleImpact (Runtime class dictionary)
- gui.impl.battle.death_cam.marker_view.DeathCamHudViewModel — DECLARES_METHOD → gui.impl.battle.death_cam.marker_view.DeathCamHudViewModel.setAngleRicochet (Runtime class dictionary)
- gui.impl.battle.death_cam.marker_view.DeathCamHudViewModel — DECLARES_METHOD → gui.impl.battle.death_cam.marker_view.DeathCamHudViewModel.setArmorNominal (Runtime class dictionary)
- gui.impl.battle.death_cam.marker_view.DeathCamHudViewModel — DECLARES_METHOD → gui.impl.battle.death_cam.marker_view.DeathCamHudViewModel.setArmorRelative (Runtime class dictionary)
- gui.impl.battle.death_cam.marker_view.DeathCamHudViewModel — DECLARES_METHOD → gui.impl.battle.death_cam.marker_view.DeathCamHudViewModel.setCaliberRule (Runtime class dictionary)
- gui.impl.battle.death_cam.marker_view.DeathCamHudViewModel — DECLARES_METHOD → gui.impl.battle.death_cam.marker_view.DeathCamHudViewModel.setDamageDistanceModifier (Runtime class dictionary)
- gui.impl.battle.death_cam.marker_view.DeathCamHudViewModel — DECLARES_METHOD → gui.impl.battle.death_cam.marker_view.DeathCamHudViewModel.setDeathReason (Runtime class dictionary)
- gui.impl.battle.death_cam.marker_view.DeathCamHudViewModel — DECLARES_METHOD → gui.impl.battle.death_cam.marker_view.DeathCamHudViewModel.setHasDistanceFalloff (Runtime class dictionary)
- gui.impl.battle.death_cam.marker_view.DeathCamHudViewModel — DECLARES_METHOD → gui.impl.battle.death_cam.marker_view.DeathCamHudViewModel.setImpactMode (Runtime class dictionary)
- gui.impl.battle.death_cam.marker_view.DeathCamHudViewModel — DECLARES_METHOD → gui.impl.battle.death_cam.marker_view.DeathCamHudViewModel.setIsAdvanced (Runtime class dictionary)
- gui.impl.battle.death_cam.marker_view.DeathCamHudViewModel — DECLARES_METHOD → gui.impl.battle.death_cam.marker_view.DeathCamHudViewModel.setIsKillerUnspotted (Runtime class dictionary)
- gui.impl.battle.death_cam.marker_view.DeathCamHudViewModel — DECLARES_METHOD → gui.impl.battle.death_cam.marker_view.DeathCamHudViewModel.setIsMarkerVisible (Runtime class dictionary)
- gui.impl.battle.death_cam.marker_view.DeathCamHudViewModel — DECLARES_METHOD → gui.impl.battle.death_cam.marker_view.DeathCamHudViewModel.setIsSimplified (Runtime class dictionary)
- gui.impl.battle.death_cam.marker_view.DeathCamHudViewModel — DECLARES_METHOD → gui.impl.battle.death_cam.marker_view.DeathCamHudViewModel.setModeShellIcon (Runtime class dictionary)
- gui.impl.battle.death_cam.marker_view.DeathCamHudViewModel — DECLARES_METHOD → gui.impl.battle.death_cam.marker_view.DeathCamHudViewModel.setPhase (Runtime class dictionary)
- gui.impl.battle.death_cam.marker_view.DeathCamHudViewModel — DECLARES_METHOD → gui.impl.battle.death_cam.marker_view.DeathCamHudViewModel.setPhaseDuration (Runtime class dictionary)
- gui.impl.battle.death_cam.marker_view.DeathCamHudViewModel — DECLARES_METHOD → gui.impl.battle.death_cam.marker_view.DeathCamHudViewModel.setPhaseTimePassed (Runtime class dictionary)
- gui.impl.battle.death_cam.marker_view.DeathCamHudViewModel — DECLARES_METHOD → gui.impl.battle.death_cam.marker_view.DeathCamHudViewModel.setShellArmorAngleGain (Runtime class dictionary)
- gui.impl.battle.death_cam.marker_view.DeathCamHudViewModel — DECLARES_METHOD → gui.impl.battle.death_cam.marker_view.DeathCamHudViewModel.setShellCaliber (Runtime class dictionary)
- gui.impl.battle.death_cam.marker_view.DeathCamHudViewModel — DECLARES_METHOD → gui.impl.battle.death_cam.marker_view.DeathCamHudViewModel.setShellDamageBasic (Runtime class dictionary)
- gui.impl.battle.death_cam.marker_view.DeathCamHudViewModel — DECLARES_METHOD → gui.impl.battle.death_cam.marker_view.DeathCamHudViewModel.setShellDamageBurst (Runtime class dictionary)
- gui.impl.battle.death_cam.marker_view.DeathCamHudViewModel — DECLARES_METHOD → gui.impl.battle.death_cam.marker_view.DeathCamHudViewModel.setShellDamageEffective (Runtime class dictionary)
- gui.impl.battle.death_cam.marker_view.DeathCamHudViewModel — DECLARES_METHOD → gui.impl.battle.death_cam.marker_view.DeathCamHudViewModel.setShellDamageLossDistance (Runtime class dictionary)
- gui.impl.battle.death_cam.marker_view.DeathCamHudViewModel — DECLARES_METHOD → gui.impl.battle.death_cam.marker_view.DeathCamHudViewModel.setShellDamageLossProtectionHe (Runtime class dictionary)
- gui.impl.battle.death_cam.marker_view.DeathCamHudViewModel — DECLARES_METHOD → gui.impl.battle.death_cam.marker_view.DeathCamHudViewModel.setShellDamageLossProtectionSpallLiner (Runtime class dictionary)
- gui.impl.battle.death_cam.marker_view.DeathCamHudViewModel — DECLARES_METHOD → gui.impl.battle.death_cam.marker_view.DeathCamHudViewModel.setShellDamageRandomizationFactor (Runtime class dictionary)
- gui.impl.battle.death_cam.marker_view.DeathCamHudViewModel — DECLARES_METHOD → gui.impl.battle.death_cam.marker_view.DeathCamHudViewModel.setShellIcon (Runtime class dictionary)
- gui.impl.battle.death_cam.marker_view.DeathCamHudViewModel — DECLARES_METHOD → gui.impl.battle.death_cam.marker_view.DeathCamHudViewModel.setShellPenetrationBasic (Runtime class dictionary)
- gui.impl.battle.death_cam.marker_view.DeathCamHudViewModel — DECLARES_METHOD → gui.impl.battle.death_cam.marker_view.DeathCamHudViewModel.setShellPenetrationEffective (Runtime class dictionary)
- gui.impl.battle.death_cam.marker_view.DeathCamHudViewModel — DECLARES_METHOD → gui.impl.battle.death_cam.marker_view.DeathCamHudViewModel.setShellType (Runtime class dictionary)
- gui.impl.battle.death_cam.marker_view.DeathCamHudViewModel — DECLARES_METHOD → gui.impl.battle.death_cam.marker_view.DeathCamHudViewModel.setShellVelocityBasic (Runtime class dictionary)
- gui.impl.battle.death_cam.marker_view.DeathCamHudViewModel — DECLARES_METHOD → gui.impl.battle.death_cam.marker_view.DeathCamHudViewModel.setShootDistance (Runtime class dictionary)
- gui.impl.battle.death_cam.marker_view.DeathCamHudViewModel — DECLARES_PROPERTY → gui.impl.battle.death_cam.marker_view.DeathCamHudViewModel.hud (Runtime property descriptor)
- gui.impl.battle.death_cam.marker_view.DeathCamHudViewModel — DECLARES_PROPERTY → gui.impl.battle.death_cam.marker_view.DeathCamHudViewModel.marker (Runtime property descriptor)
- gui.impl.battle.death_cam.marker_view.DeathCamHudViewModel — INHERITS → frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.battle.death_cam.marker_view.DeathCamMarkerView — DECLARES_METHOD → gui.impl.battle.death_cam.marker_view.DeathCamMarkerView._DeathCamMarkerView__addListeners (Runtime class dictionary)
- gui.impl.battle.death_cam.marker_view.DeathCamMarkerView — DECLARES_METHOD → gui.impl.battle.death_cam.marker_view.DeathCamMarkerView._DeathCamMarkerView__getCaliberMarkerPositions (Runtime class dictionary)
- gui.impl.battle.death_cam.marker_view.DeathCamMarkerView — DECLARES_METHOD → gui.impl.battle.death_cam.marker_view.DeathCamMarkerView._DeathCamMarkerView__getMechanicShotModeIcon (Runtime class dictionary)
- gui.impl.battle.death_cam.marker_view.DeathCamMarkerView — DECLARES_METHOD → gui.impl.battle.death_cam.marker_view.DeathCamMarkerView._DeathCamMarkerView__hideMarker (Runtime class dictionary)
- gui.impl.battle.death_cam.marker_view.DeathCamMarkerView — DECLARES_METHOD → gui.impl.battle.death_cam.marker_view.DeathCamMarkerView._DeathCamMarkerView__initializeModel (Runtime class dictionary)
- gui.impl.battle.death_cam.marker_view.DeathCamMarkerView — DECLARES_METHOD → gui.impl.battle.death_cam.marker_view.DeathCamMarkerView._DeathCamMarkerView__isSimplifiedView (Runtime class dictionary)
- gui.impl.battle.death_cam.marker_view.DeathCamMarkerView — DECLARES_METHOD → gui.impl.battle.death_cam.marker_view.DeathCamMarkerView._DeathCamMarkerView__onKillCamStateChanged (Runtime class dictionary)
- gui.impl.battle.death_cam.marker_view.DeathCamMarkerView — DECLARES_METHOD → gui.impl.battle.death_cam.marker_view.DeathCamMarkerView._DeathCamMarkerView__onMarkerDisplayChanged (Runtime class dictionary)
- gui.impl.battle.death_cam.marker_view.DeathCamMarkerView — DECLARES_METHOD → gui.impl.battle.death_cam.marker_view.DeathCamMarkerView._DeathCamMarkerView__removeListeners (Runtime class dictionary)
- gui.impl.battle.death_cam.marker_view.DeathCamMarkerView — DECLARES_METHOD → gui.impl.battle.death_cam.marker_view.DeathCamMarkerView._DeathCamMarkerView__showDistanceMarker (Runtime class dictionary)
- gui.impl.battle.death_cam.marker_view.DeathCamMarkerView — DECLARES_METHOD → gui.impl.battle.death_cam.marker_view.DeathCamMarkerView._DeathCamMarkerView__showGunMarker (Runtime class dictionary)
- gui.impl.battle.death_cam.marker_view.DeathCamMarkerView — DECLARES_METHOD → gui.impl.battle.death_cam.marker_view.DeathCamMarkerView._DeathCamMarkerView__showImpactMarker (Runtime class dictionary)
- gui.impl.battle.death_cam.marker_view.DeathCamMarkerView — DECLARES_METHOD → gui.impl.battle.death_cam.marker_view.DeathCamMarkerView._DeathCamMarkerView__showMarker (Runtime class dictionary)
- gui.impl.battle.death_cam.marker_view.DeathCamMarkerView — DECLARES_METHOD → gui.impl.battle.death_cam.marker_view.DeathCamMarkerView._DeathCamMarkerView__updateDistanceMarkerModel (Runtime class dictionary)
- gui.impl.battle.death_cam.marker_view.DeathCamMarkerView — DECLARES_METHOD → gui.impl.battle.death_cam.marker_view.DeathCamMarkerView._DeathCamMarkerView__updateDistanceMarkerParameters (Runtime class dictionary)
- gui.impl.battle.death_cam.marker_view.DeathCamMarkerView — DECLARES_METHOD → gui.impl.battle.death_cam.marker_view.DeathCamMarkerView._DeathCamMarkerView__updateGunMarkerModel (Runtime class dictionary)
- gui.impl.battle.death_cam.marker_view.DeathCamMarkerView — DECLARES_METHOD → gui.impl.battle.death_cam.marker_view.DeathCamMarkerView._DeathCamMarkerView__updateGunMarkerParameters (Runtime class dictionary)
- gui.impl.battle.death_cam.marker_view.DeathCamMarkerView — DECLARES_METHOD → gui.impl.battle.death_cam.marker_view.DeathCamMarkerView._DeathCamMarkerView__updateImpactMarkerModel (Runtime class dictionary)
- gui.impl.battle.death_cam.marker_view.DeathCamMarkerView — DECLARES_METHOD → gui.impl.battle.death_cam.marker_view.DeathCamMarkerView._DeathCamMarkerView__updateImpactMarkerParameters (Runtime class dictionary)
- gui.impl.battle.death_cam.marker_view.DeathCamMarkerView — DECLARES_METHOD → gui.impl.battle.death_cam.marker_view.DeathCamMarkerView._DeathCamMarkerView__updateMarkerPosition (Runtime class dictionary)
- gui.impl.battle.death_cam.marker_view.DeathCamMarkerView — DECLARES_METHOD → gui.impl.battle.death_cam.marker_view.DeathCamMarkerView._DeathCamMarkerView__updateViewModelSettings (Runtime class dictionary)
- gui.impl.battle.death_cam.marker_view.DeathCamMarkerView — DECLARES_METHOD → gui.impl.battle.death_cam.marker_view.DeathCamMarkerView.finalize (Runtime class dictionary)
- gui.impl.battle.death_cam.marker_view.DeathCamMarkerView — DECLARES_METHOD → gui.impl.battle.death_cam.marker_view.DeathCamMarkerView.initialize (Runtime class dictionary)
- gui.impl.battle.death_cam.marker_view.DeathCamMarkerView — DECLARES_PROPERTY → gui.impl.battle.death_cam.marker_view.DeathCamMarkerView.viewModel (Runtime property descriptor)
- gui.impl.battle.death_cam.marker_view.DeathCamMarkerView — INHERITS → frameworks.wulf.view.submodel_presenter.SubModelPresenter (Runtime class __bases__)
- gui.impl.battle.death_cam.marker_view.DeathCamMarkerView — INHERITS → gui.prb_control.entities.listener.IGlobalListener (Runtime class __bases__)
- gui.impl.battle.death_cam.marker_view.DeathReason — INHERITS → enum.Enum (Runtime class __bases__)
- gui.impl.battle.death_cam.marker_view.DistanceMarkerData — DECLARES_METHOD → gui.impl.battle.death_cam.marker_view.DistanceMarkerData._asdict (Runtime class dictionary)
- gui.impl.battle.death_cam.marker_view.DistanceMarkerData — DECLARES_METHOD → gui.impl.battle.death_cam.marker_view.DistanceMarkerData._make (Runtime class dictionary)
- gui.impl.battle.death_cam.marker_view.DistanceMarkerData — DECLARES_METHOD → gui.impl.battle.death_cam.marker_view.DistanceMarkerData._replace (Runtime class dictionary)
- gui.impl.battle.death_cam.marker_view.DistanceMarkerData — DECLARES_PROPERTY → gui.impl.battle.death_cam.marker_view.DistanceMarkerData.impactPoint (Runtime property descriptor)
- gui.impl.battle.death_cam.marker_view.DistanceMarkerData — DECLARES_PROPERTY → gui.impl.battle.death_cam.marker_view.DistanceMarkerData.isAttackerSpotted (Runtime property descriptor)
- gui.impl.battle.death_cam.marker_view.DistanceMarkerData — DECLARES_PROPERTY → gui.impl.battle.death_cam.marker_view.DistanceMarkerData.mechanicsInfo (Runtime property descriptor)
- gui.impl.battle.death_cam.marker_view.DistanceMarkerData — DECLARES_PROPERTY → gui.impl.battle.death_cam.marker_view.DistanceMarkerData.phaseDuration (Runtime property descriptor)
- gui.impl.battle.death_cam.marker_view.DistanceMarkerData — DECLARES_PROPERTY → gui.impl.battle.death_cam.marker_view.DistanceMarkerData.projectile (Runtime property descriptor)
- gui.impl.battle.death_cam.marker_view.DistanceMarkerData — INHERITS → __builtin__.tuple (Runtime class __bases__)
- gui.impl.battle.death_cam.marker_view.GunMarkerData — DECLARES_METHOD → gui.impl.battle.death_cam.marker_view.GunMarkerData._asdict (Runtime class dictionary)
- gui.impl.battle.death_cam.marker_view.GunMarkerData — DECLARES_METHOD → gui.impl.battle.death_cam.marker_view.GunMarkerData._make (Runtime class dictionary)
- gui.impl.battle.death_cam.marker_view.GunMarkerData — DECLARES_METHOD → gui.impl.battle.death_cam.marker_view.GunMarkerData._replace (Runtime class dictionary)
- gui.impl.battle.death_cam.marker_view.GunMarkerData — DECLARES_PROPERTY → gui.impl.battle.death_cam.marker_view.GunMarkerData.mechanicsInfo (Runtime property descriptor)
- gui.impl.battle.death_cam.marker_view.GunMarkerData — DECLARES_PROPERTY → gui.impl.battle.death_cam.marker_view.GunMarkerData.phaseDuration (Runtime property descriptor)
- gui.impl.battle.death_cam.marker_view.GunMarkerData — DECLARES_PROPERTY → gui.impl.battle.death_cam.marker_view.GunMarkerData.projectile (Runtime property descriptor)
- gui.impl.battle.death_cam.marker_view.GunMarkerData — DECLARES_PROPERTY → gui.impl.battle.death_cam.marker_view.GunMarkerData.projectileOrigin (Runtime property descriptor)
- gui.impl.battle.death_cam.marker_view.GunMarkerData — DECLARES_PROPERTY → gui.impl.battle.death_cam.marker_view.GunMarkerData.simulatedKillerGunInfo (Runtime property descriptor)
- gui.impl.battle.death_cam.marker_view.GunMarkerData — INHERITS → __builtin__.tuple (Runtime class __bases__)
- gui.impl.battle.death_cam.marker_view.IBattleSessionProvider — DECLARES_METHOD → gui.impl.battle.death_cam.marker_view.IBattleSessionProvider.addArenaCtrl (Runtime class dictionary)
- gui.impl.battle.death_cam.marker_view.IBattleSessionProvider — DECLARES_METHOD → gui.impl.battle.death_cam.marker_view.IBattleSessionProvider.addHitDirection (Runtime class dictionary)
- gui.impl.battle.death_cam.marker_view.IBattleSessionProvider — DECLARES_METHOD → gui.impl.battle.death_cam.marker_view.IBattleSessionProvider.addViewComponent (Runtime class dictionary)
- gui.impl.battle.death_cam.marker_view.IBattleSessionProvider — DECLARES_METHOD → gui.impl.battle.death_cam.marker_view.IBattleSessionProvider.exit (Runtime class dictionary)
- gui.impl.battle.death_cam.marker_view.IBattleSessionProvider — DECLARES_METHOD → gui.impl.battle.death_cam.marker_view.IBattleSessionProvider.getArenaDP (Runtime class dictionary)
- gui.impl.battle.death_cam.marker_view.IBattleSessionProvider — DECLARES_METHOD → gui.impl.battle.death_cam.marker_view.IBattleSessionProvider.getCtx (Runtime class dictionary)
- gui.impl.battle.death_cam.marker_view.IBattleSessionProvider — DECLARES_METHOD → gui.impl.battle.death_cam.marker_view.IBattleSessionProvider.getExitResult (Runtime class dictionary)
- gui.impl.battle.death_cam.marker_view.IBattleSessionProvider — DECLARES_METHOD → gui.impl.battle.death_cam.marker_view.IBattleSessionProvider.handleContexChatCommand (Runtime class dictionary)
- gui.impl.battle.death_cam.marker_view.IBattleSessionProvider — DECLARES_METHOD → gui.impl.battle.death_cam.marker_view.IBattleSessionProvider.handleShortcutChatCommand (Runtime class dictionary)
- gui.impl.battle.death_cam.marker_view.IBattleSessionProvider — DECLARES_METHOD → gui.impl.battle.death_cam.marker_view.IBattleSessionProvider.invalidateVehicleState (Runtime class dictionary)
- gui.impl.battle.death_cam.marker_view.IBattleSessionProvider — DECLARES_METHOD → gui.impl.battle.death_cam.marker_view.IBattleSessionProvider.movingToRespawnBase (Runtime class dictionary)
- gui.impl.battle.death_cam.marker_view.IBattleSessionProvider — DECLARES_METHOD → gui.impl.battle.death_cam.marker_view.IBattleSessionProvider.registerViewComponents (Runtime class dictionary)
- gui.impl.battle.death_cam.marker_view.IBattleSessionProvider — DECLARES_METHOD → gui.impl.battle.death_cam.marker_view.IBattleSessionProvider.registerViewComponentsCtrl (Runtime class dictionary)
- gui.impl.battle.death_cam.marker_view.IBattleSessionProvider — DECLARES_METHOD → gui.impl.battle.death_cam.marker_view.IBattleSessionProvider.removeArenaCtrl (Runtime class dictionary)
- gui.impl.battle.death_cam.marker_view.IBattleSessionProvider — DECLARES_METHOD → gui.impl.battle.death_cam.marker_view.IBattleSessionProvider.removeViewComponent (Runtime class dictionary)
- gui.impl.battle.death_cam.marker_view.IBattleSessionProvider — DECLARES_METHOD → gui.impl.battle.death_cam.marker_view.IBattleSessionProvider.repairPointAction (Runtime class dictionary)
- gui.impl.battle.death_cam.marker_view.IBattleSessionProvider — DECLARES_METHOD → gui.impl.battle.death_cam.marker_view.IBattleSessionProvider.sendRequest (Runtime class dictionary)
- gui.impl.battle.death_cam.marker_view.IBattleSessionProvider — DECLARES_METHOD → gui.impl.battle.death_cam.marker_view.IBattleSessionProvider.setPlayerVehicle (Runtime class dictionary)
- gui.impl.battle.death_cam.marker_view.IBattleSessionProvider — DECLARES_METHOD → gui.impl.battle.death_cam.marker_view.IBattleSessionProvider.setVehicleHealth (Runtime class dictionary)
- gui.impl.battle.death_cam.marker_view.IBattleSessionProvider — DECLARES_METHOD → gui.impl.battle.death_cam.marker_view.IBattleSessionProvider.start (Runtime class dictionary)
- gui.impl.battle.death_cam.marker_view.IBattleSessionProvider — DECLARES_METHOD → gui.impl.battle.death_cam.marker_view.IBattleSessionProvider.startVehicleVisual (Runtime class dictionary)
- gui.impl.battle.death_cam.marker_view.IBattleSessionProvider — DECLARES_METHOD → gui.impl.battle.death_cam.marker_view.IBattleSessionProvider.stop (Runtime class dictionary)
- gui.impl.battle.death_cam.marker_view.IBattleSessionProvider — DECLARES_METHOD → gui.impl.battle.death_cam.marker_view.IBattleSessionProvider.stopVehicleVisual (Runtime class dictionary)
- gui.impl.battle.death_cam.marker_view.IBattleSessionProvider — DECLARES_METHOD → gui.impl.battle.death_cam.marker_view.IBattleSessionProvider.switchToPostmortem (Runtime class dictionary)
- gui.impl.battle.death_cam.marker_view.IBattleSessionProvider — DECLARES_METHOD → gui.impl.battle.death_cam.marker_view.IBattleSessionProvider.switchVehicle (Runtime class dictionary)
- gui.impl.battle.death_cam.marker_view.IBattleSessionProvider — DECLARES_METHOD → gui.impl.battle.death_cam.marker_view.IBattleSessionProvider.updateAvatarPrivateStats (Runtime class dictionary)
- gui.impl.battle.death_cam.marker_view.IBattleSessionProvider — DECLARES_METHOD → gui.impl.battle.death_cam.marker_view.IBattleSessionProvider.updateObservedVehicleData (Runtime class dictionary)
- gui.impl.battle.death_cam.marker_view.IBattleSessionProvider — DECLARES_METHOD → gui.impl.battle.death_cam.marker_view.IBattleSessionProvider.updateVehicleEffects (Runtime class dictionary)
- gui.impl.battle.death_cam.marker_view.IBattleSessionProvider — DECLARES_METHOD → gui.impl.battle.death_cam.marker_view.IBattleSessionProvider.updateVehicleQuickShellChanger (Runtime class dictionary)
- gui.impl.battle.death_cam.marker_view.IBattleSessionProvider — DECLARES_PROPERTY → gui.impl.battle.death_cam.marker_view.IBattleSessionProvider.arenaVisitor (Runtime property descriptor)
- gui.impl.battle.death_cam.marker_view.IBattleSessionProvider — DECLARES_PROPERTY → gui.impl.battle.death_cam.marker_view.IBattleSessionProvider.battleCache (Runtime property descriptor)
- gui.impl.battle.death_cam.marker_view.IBattleSessionProvider — DECLARES_PROPERTY → gui.impl.battle.death_cam.marker_view.IBattleSessionProvider.dynamic (Runtime property descriptor)
- gui.impl.battle.death_cam.marker_view.IBattleSessionProvider — DECLARES_PROPERTY → gui.impl.battle.death_cam.marker_view.IBattleSessionProvider.invitations (Runtime property descriptor)
- gui.impl.battle.death_cam.marker_view.IBattleSessionProvider — DECLARES_PROPERTY → gui.impl.battle.death_cam.marker_view.IBattleSessionProvider.isReplayPlaying (Runtime property descriptor)
- gui.impl.battle.death_cam.marker_view.IBattleSessionProvider — DECLARES_PROPERTY → gui.impl.battle.death_cam.marker_view.IBattleSessionProvider.shared (Runtime property descriptor)
- gui.impl.battle.death_cam.marker_view.IBattleSessionProvider — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.battle.death_cam.marker_view.IGlobalListener — DECLARES_METHOD → gui.impl.battle.death_cam.marker_view.IGlobalListener.onPrbEntitySwitched (Runtime class dictionary)
- gui.impl.battle.death_cam.marker_view.IGlobalListener — DECLARES_METHOD → gui.impl.battle.death_cam.marker_view.IGlobalListener.onPrbEntitySwitching (Runtime class dictionary)
- gui.impl.battle.death_cam.marker_view.IGlobalListener — DECLARES_METHOD → gui.impl.battle.death_cam.marker_view.IGlobalListener.startGlobalListening (Runtime class dictionary)
- gui.impl.battle.death_cam.marker_view.IGlobalListener — DECLARES_METHOD → gui.impl.battle.death_cam.marker_view.IGlobalListener.stopGlobalListening (Runtime class dictionary)
- gui.impl.battle.death_cam.marker_view.IGlobalListener — INHERITS → gui.prb_control.entities.base.legacy.listener.ILegacyListener (Runtime class __bases__)
- gui.impl.battle.death_cam.marker_view.IGlobalListener — INHERITS → gui.prb_control.entities.base.listener.IPrbListener (Runtime class __bases__)
- gui.impl.battle.death_cam.marker_view.IGlobalListener — INHERITS → gui.prb_control.entities.base.pre_queue.listener.IPreQueueListener (Runtime class __bases__)
- gui.impl.battle.death_cam.marker_view.IGlobalListener — INHERITS → gui.prb_control.entities.base.unit.listener.IStrongholdListener (Runtime class __bases__)
- gui.impl.battle.death_cam.marker_view.IGlobalListener — INHERITS → gui.prb_control.entities.base.unit.listener.IUnitListener (Runtime class __bases__)
- gui.impl.battle.death_cam.marker_view.ImpactMarkerData — DECLARES_METHOD → gui.impl.battle.death_cam.marker_view.ImpactMarkerData._asdict (Runtime class dictionary)
- gui.impl.battle.death_cam.marker_view.ImpactMarkerData — DECLARES_METHOD → gui.impl.battle.death_cam.marker_view.ImpactMarkerData._make (Runtime class dictionary)
- gui.impl.battle.death_cam.marker_view.ImpactMarkerData — DECLARES_METHOD → gui.impl.battle.death_cam.marker_view.ImpactMarkerData._replace (Runtime class dictionary)
- gui.impl.battle.death_cam.marker_view.ImpactMarkerData — DECLARES_PROPERTY → gui.impl.battle.death_cam.marker_view.ImpactMarkerData.causeOfDeath (Runtime property descriptor)
- gui.impl.battle.death_cam.marker_view.ImpactMarkerData — DECLARES_PROPERTY → gui.impl.battle.death_cam.marker_view.ImpactMarkerData.impactType (Runtime property descriptor)
- gui.impl.battle.death_cam.marker_view.ImpactMarkerData — DECLARES_PROPERTY → gui.impl.battle.death_cam.marker_view.ImpactMarkerData.phaseDuration (Runtime property descriptor)
- gui.impl.battle.death_cam.marker_view.ImpactMarkerData — DECLARES_PROPERTY → gui.impl.battle.death_cam.marker_view.ImpactMarkerData.projectile (Runtime property descriptor)
- gui.impl.battle.death_cam.marker_view.ImpactMarkerData — DECLARES_PROPERTY → gui.impl.battle.death_cam.marker_view.ImpactMarkerData.relativeArmor (Runtime property descriptor)
- gui.impl.battle.death_cam.marker_view.ImpactMarkerData — DECLARES_PROPERTY → gui.impl.battle.death_cam.marker_view.ImpactMarkerData.victimIsNotSpotted (Runtime property descriptor)
- gui.impl.battle.death_cam.marker_view.ImpactMarkerData — INHERITS → __builtin__.tuple (Runtime class __bases__)
- gui.impl.battle.death_cam.marker_view.ImpactMode — INHERITS → enum.Enum (Runtime class __bases__)
- gui.impl.battle.death_cam.marker_view.KillCamInfoMarkerType — INHERITS → enum.Enum (Runtime class __bases__)
- gui.impl.battle.death_cam.marker_view.MechanicsEnum — INHERITS → enum.Enum (Runtime class __bases__)
- gui.impl.battle.death_cam.marker_view.Phase — INHERITS → enum.Enum (Runtime class __bases__)
- gui.impl.battle.death_cam.marker_view.ShellType — INHERITS → enum.Enum (Runtime class __bases__)
- gui.impl.battle.death_cam.marker_view.SubModelPresenter — DECLARES_METHOD → gui.impl.battle.death_cam.marker_view.SubModelPresenter.clear (Runtime class dictionary)
- gui.impl.battle.death_cam.marker_view.SubModelPresenter — DECLARES_METHOD → gui.impl.battle.death_cam.marker_view.SubModelPresenter.createContextMenu (Runtime class dictionary)
- gui.impl.battle.death_cam.marker_view.SubModelPresenter — DECLARES_METHOD → gui.impl.battle.death_cam.marker_view.SubModelPresenter.createContextMenuContent (Runtime class dictionary)
- gui.impl.battle.death_cam.marker_view.SubModelPresenter — DECLARES_METHOD → gui.impl.battle.death_cam.marker_view.SubModelPresenter.createPopOver (Runtime class dictionary)
- gui.impl.battle.death_cam.marker_view.SubModelPresenter — DECLARES_METHOD → gui.impl.battle.death_cam.marker_view.SubModelPresenter.createPopOverContent (Runtime class dictionary)
- gui.impl.battle.death_cam.marker_view.SubModelPresenter — DECLARES_METHOD → gui.impl.battle.death_cam.marker_view.SubModelPresenter.createToolTip (Runtime class dictionary)
- gui.impl.battle.death_cam.marker_view.SubModelPresenter — DECLARES_METHOD → gui.impl.battle.death_cam.marker_view.SubModelPresenter.createToolTipContent (Runtime class dictionary)
- gui.impl.battle.death_cam.marker_view.SubModelPresenter — DECLARES_METHOD → gui.impl.battle.death_cam.marker_view.SubModelPresenter.finalize (Runtime class dictionary)
- gui.impl.battle.death_cam.marker_view.SubModelPresenter — DECLARES_METHOD → gui.impl.battle.death_cam.marker_view.SubModelPresenter.getParentWindow (Runtime class dictionary)
- gui.impl.battle.death_cam.marker_view.SubModelPresenter — DECLARES_METHOD → gui.impl.battle.death_cam.marker_view.SubModelPresenter.getViewModel (Runtime class dictionary)
- gui.impl.battle.death_cam.marker_view.SubModelPresenter — DECLARES_METHOD → gui.impl.battle.death_cam.marker_view.SubModelPresenter.initialize (Runtime class dictionary)
- gui.impl.battle.death_cam.marker_view.SubModelPresenter — DECLARES_PROPERTY → gui.impl.battle.death_cam.marker_view.SubModelPresenter.isLoaded (Runtime property descriptor)
- gui.impl.battle.death_cam.marker_view.SubModelPresenter — DECLARES_PROPERTY → gui.impl.battle.death_cam.marker_view.SubModelPresenter.parentView (Runtime property descriptor)
- gui.impl.battle.death_cam.marker_view.SubModelPresenter — INHERITS → helpers.events_handler.EventsHandler (Runtime class __bases__)
- gui.impl.battle.death_cam.marker_view — EXPOSES_RUNTIME_INSTANCE → BWLogging.BWLogger (Instance found in module global namespace)
- gui.impl.battle.death_cam.marker_view — IMPORTS → BigWorld (Runtime module namespace reference)
- gui.impl.battle.death_cam.marker_view — IMPORTS → GUI (Runtime module namespace reference)
- gui.impl.battle.death_cam.marker_view — IMPORTS → Math (Runtime module namespace reference)
- gui.impl.battle.death_cam.marker_view — IMPORTS → helpers.dependency (Runtime module namespace reference)
- gui.impl.battle.death_cam.marker_view — IMPORTS → items.vehicles (Runtime module namespace reference)
- gui.impl.battle.death_cam.marker_view — IMPORTS → logging (Runtime module namespace reference)
- gui.impl.battle.death_cam.marker_view — IMPORTS → math (Runtime module namespace reference)
- gui.impl.battle.death_cam.marker_view — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-12T22:47:32Z | runtime_introspection | Read-only REPL inventory: 202 symbols and 210 relationships.
