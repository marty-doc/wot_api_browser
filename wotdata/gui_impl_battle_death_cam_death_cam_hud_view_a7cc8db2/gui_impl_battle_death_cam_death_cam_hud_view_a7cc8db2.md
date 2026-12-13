# gui.impl.battle.death_cam.death_cam_hud_view runtime API

- Module: gui.impl.battle.death_cam.death_cam_hud_view
- Status: runtime_inspected
- Last researched (UTC): 2026-12-12T22:47:32Z
- Symbols: 140
- Resources: 0

## Runtime symbols

### gui.impl.battle.death_cam.death_cam_hud_view

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 19, 
  "attribute_names": [
    "DeathCamHudView", 
    "DeathCamHudViewModel", 
    "DeathCamMarkerView", 
    "DeathCamUIView", 
    "List", 
    "R", 
    "Union", 
    "ViewFlags", 
    "ViewImpl", 
    "ViewSettings", 
    "_logger", 
    "absolute_import", 
    "logging"
  ]
}

### gui.impl.battle.death_cam.death_cam_hud_view.DeathCamHudView

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
  "attribute_names": [
    "_DeathCamHudView__subviews", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_finalize", 
    "_onLoading", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_impl.ViewImpl"
  ]
}

### gui.impl.battle.death_cam.death_cam_hud_view.DeathCamHudView._finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.death_cam.death_cam_hud_view.DeathCamHudView"
}

### gui.impl.battle.death_cam.death_cam_hud_view.DeathCamHudView._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.death_cam.death_cam_hud_view.DeathCamHudView"
}

### gui.impl.battle.death_cam.death_cam_hud_view.DeathCamHudView.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.battle.death_cam.death_cam_hud_view.DeathCamHudView"
}

### gui.impl.battle.death_cam.death_cam_hud_view.DeathCamHudViewModel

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

### gui.impl.battle.death_cam.death_cam_hud_view.DeathCamHudViewModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.death_cam.death_cam_hud_view.DeathCamHudViewModel"
}

### gui.impl.battle.death_cam.death_cam_hud_view.DeathCamHudViewModel.getAngleFailure

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.death_cam.death_cam_hud_view.DeathCamHudViewModel"
}

### gui.impl.battle.death_cam.death_cam_hud_view.DeathCamHudViewModel.getAngleImpact

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.death_cam.death_cam_hud_view.DeathCamHudViewModel"
}

### gui.impl.battle.death_cam.death_cam_hud_view.DeathCamHudViewModel.getAngleRicochet

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.death_cam.death_cam_hud_view.DeathCamHudViewModel"
}

### gui.impl.battle.death_cam.death_cam_hud_view.DeathCamHudViewModel.getArmorNominal

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.death_cam.death_cam_hud_view.DeathCamHudViewModel"
}

### gui.impl.battle.death_cam.death_cam_hud_view.DeathCamHudViewModel.getArmorRelative

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.death_cam.death_cam_hud_view.DeathCamHudViewModel"
}

### gui.impl.battle.death_cam.death_cam_hud_view.DeathCamHudViewModel.getCaliberRule

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.death_cam.death_cam_hud_view.DeathCamHudViewModel"
}

### gui.impl.battle.death_cam.death_cam_hud_view.DeathCamHudViewModel.getDamageDistanceModifier

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.death_cam.death_cam_hud_view.DeathCamHudViewModel"
}

### gui.impl.battle.death_cam.death_cam_hud_view.DeathCamHudViewModel.getDeathReason

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.death_cam.death_cam_hud_view.DeathCamHudViewModel"
}

### gui.impl.battle.death_cam.death_cam_hud_view.DeathCamHudViewModel.getHasDistanceFalloff

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.death_cam.death_cam_hud_view.DeathCamHudViewModel"
}

### gui.impl.battle.death_cam.death_cam_hud_view.DeathCamHudViewModel.getHudType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.death_cam.death_cam_hud_view.DeathCamHudViewModel"
}

### gui.impl.battle.death_cam.death_cam_hud_view.DeathCamHudViewModel.getImpactMode

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.death_cam.death_cam_hud_view.DeathCamHudViewModel"
}

### gui.impl.battle.death_cam.death_cam_hud_view.DeathCamHudViewModel.getIsAdvanced

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.death_cam.death_cam_hud_view.DeathCamHudViewModel"
}

### gui.impl.battle.death_cam.death_cam_hud_view.DeathCamHudViewModel.getIsKillerUnspotted

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.death_cam.death_cam_hud_view.DeathCamHudViewModel"
}

### gui.impl.battle.death_cam.death_cam_hud_view.DeathCamHudViewModel.getIsMarkerVisible

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.death_cam.death_cam_hud_view.DeathCamHudViewModel"
}

### gui.impl.battle.death_cam.death_cam_hud_view.DeathCamHudViewModel.getIsSimplified

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.death_cam.death_cam_hud_view.DeathCamHudViewModel"
}

### gui.impl.battle.death_cam.death_cam_hud_view.DeathCamHudViewModel.getMarkerType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.death_cam.death_cam_hud_view.DeathCamHudViewModel"
}

### gui.impl.battle.death_cam.death_cam_hud_view.DeathCamHudViewModel.getModeShellIcon

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.death_cam.death_cam_hud_view.DeathCamHudViewModel"
}

### gui.impl.battle.death_cam.death_cam_hud_view.DeathCamHudViewModel.getPhase

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.death_cam.death_cam_hud_view.DeathCamHudViewModel"
}

### gui.impl.battle.death_cam.death_cam_hud_view.DeathCamHudViewModel.getPhaseDuration

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.death_cam.death_cam_hud_view.DeathCamHudViewModel"
}

### gui.impl.battle.death_cam.death_cam_hud_view.DeathCamHudViewModel.getPhaseTimePassed

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.death_cam.death_cam_hud_view.DeathCamHudViewModel"
}

### gui.impl.battle.death_cam.death_cam_hud_view.DeathCamHudViewModel.getShellArmorAngleGain

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.death_cam.death_cam_hud_view.DeathCamHudViewModel"
}

### gui.impl.battle.death_cam.death_cam_hud_view.DeathCamHudViewModel.getShellCaliber

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.death_cam.death_cam_hud_view.DeathCamHudViewModel"
}

### gui.impl.battle.death_cam.death_cam_hud_view.DeathCamHudViewModel.getShellDamageBasic

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.death_cam.death_cam_hud_view.DeathCamHudViewModel"
}

### gui.impl.battle.death_cam.death_cam_hud_view.DeathCamHudViewModel.getShellDamageBurst

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.death_cam.death_cam_hud_view.DeathCamHudViewModel"
}

### gui.impl.battle.death_cam.death_cam_hud_view.DeathCamHudViewModel.getShellDamageEffective

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.death_cam.death_cam_hud_view.DeathCamHudViewModel"
}

### gui.impl.battle.death_cam.death_cam_hud_view.DeathCamHudViewModel.getShellDamageLossDistance

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.death_cam.death_cam_hud_view.DeathCamHudViewModel"
}

### gui.impl.battle.death_cam.death_cam_hud_view.DeathCamHudViewModel.getShellDamageLossProtectionHe

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.death_cam.death_cam_hud_view.DeathCamHudViewModel"
}

### gui.impl.battle.death_cam.death_cam_hud_view.DeathCamHudViewModel.getShellDamageLossProtectionSpallLiner

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.death_cam.death_cam_hud_view.DeathCamHudViewModel"
}

### gui.impl.battle.death_cam.death_cam_hud_view.DeathCamHudViewModel.getShellDamageRandomizationFactor

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.death_cam.death_cam_hud_view.DeathCamHudViewModel"
}

### gui.impl.battle.death_cam.death_cam_hud_view.DeathCamHudViewModel.getShellIcon

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.death_cam.death_cam_hud_view.DeathCamHudViewModel"
}

### gui.impl.battle.death_cam.death_cam_hud_view.DeathCamHudViewModel.getShellPenetrationBasic

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.death_cam.death_cam_hud_view.DeathCamHudViewModel"
}

### gui.impl.battle.death_cam.death_cam_hud_view.DeathCamHudViewModel.getShellPenetrationEffective

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.death_cam.death_cam_hud_view.DeathCamHudViewModel"
}

### gui.impl.battle.death_cam.death_cam_hud_view.DeathCamHudViewModel.getShellType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.death_cam.death_cam_hud_view.DeathCamHudViewModel"
}

### gui.impl.battle.death_cam.death_cam_hud_view.DeathCamHudViewModel.getShellVelocityBasic

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.death_cam.death_cam_hud_view.DeathCamHudViewModel"
}

### gui.impl.battle.death_cam.death_cam_hud_view.DeathCamHudViewModel.getShootDistance

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.death_cam.death_cam_hud_view.DeathCamHudViewModel"
}

### gui.impl.battle.death_cam.death_cam_hud_view.DeathCamHudViewModel.hud

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.battle.death_cam.death_cam_hud_view.DeathCamHudViewModel"
}

### gui.impl.battle.death_cam.death_cam_hud_view.DeathCamHudViewModel.marker

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.battle.death_cam.death_cam_hud_view.DeathCamHudViewModel"
}

### gui.impl.battle.death_cam.death_cam_hud_view.DeathCamHudViewModel.setAngleFailure

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.death_cam.death_cam_hud_view.DeathCamHudViewModel"
}

### gui.impl.battle.death_cam.death_cam_hud_view.DeathCamHudViewModel.setAngleImpact

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.death_cam.death_cam_hud_view.DeathCamHudViewModel"
}

### gui.impl.battle.death_cam.death_cam_hud_view.DeathCamHudViewModel.setAngleRicochet

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.death_cam.death_cam_hud_view.DeathCamHudViewModel"
}

### gui.impl.battle.death_cam.death_cam_hud_view.DeathCamHudViewModel.setArmorNominal

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.death_cam.death_cam_hud_view.DeathCamHudViewModel"
}

### gui.impl.battle.death_cam.death_cam_hud_view.DeathCamHudViewModel.setArmorRelative

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.death_cam.death_cam_hud_view.DeathCamHudViewModel"
}

### gui.impl.battle.death_cam.death_cam_hud_view.DeathCamHudViewModel.setCaliberRule

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.death_cam.death_cam_hud_view.DeathCamHudViewModel"
}

### gui.impl.battle.death_cam.death_cam_hud_view.DeathCamHudViewModel.setDamageDistanceModifier

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.death_cam.death_cam_hud_view.DeathCamHudViewModel"
}

### gui.impl.battle.death_cam.death_cam_hud_view.DeathCamHudViewModel.setDeathReason

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.death_cam.death_cam_hud_view.DeathCamHudViewModel"
}

### gui.impl.battle.death_cam.death_cam_hud_view.DeathCamHudViewModel.setHasDistanceFalloff

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.death_cam.death_cam_hud_view.DeathCamHudViewModel"
}

### gui.impl.battle.death_cam.death_cam_hud_view.DeathCamHudViewModel.setImpactMode

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.death_cam.death_cam_hud_view.DeathCamHudViewModel"
}

### gui.impl.battle.death_cam.death_cam_hud_view.DeathCamHudViewModel.setIsAdvanced

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.death_cam.death_cam_hud_view.DeathCamHudViewModel"
}

### gui.impl.battle.death_cam.death_cam_hud_view.DeathCamHudViewModel.setIsKillerUnspotted

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.death_cam.death_cam_hud_view.DeathCamHudViewModel"
}

### gui.impl.battle.death_cam.death_cam_hud_view.DeathCamHudViewModel.setIsMarkerVisible

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.death_cam.death_cam_hud_view.DeathCamHudViewModel"
}

### gui.impl.battle.death_cam.death_cam_hud_view.DeathCamHudViewModel.setIsSimplified

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.death_cam.death_cam_hud_view.DeathCamHudViewModel"
}

### gui.impl.battle.death_cam.death_cam_hud_view.DeathCamHudViewModel.setModeShellIcon

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.death_cam.death_cam_hud_view.DeathCamHudViewModel"
}

### gui.impl.battle.death_cam.death_cam_hud_view.DeathCamHudViewModel.setPhase

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.death_cam.death_cam_hud_view.DeathCamHudViewModel"
}

### gui.impl.battle.death_cam.death_cam_hud_view.DeathCamHudViewModel.setPhaseDuration

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.death_cam.death_cam_hud_view.DeathCamHudViewModel"
}

### gui.impl.battle.death_cam.death_cam_hud_view.DeathCamHudViewModel.setPhaseTimePassed

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.death_cam.death_cam_hud_view.DeathCamHudViewModel"
}

### gui.impl.battle.death_cam.death_cam_hud_view.DeathCamHudViewModel.setShellArmorAngleGain

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.death_cam.death_cam_hud_view.DeathCamHudViewModel"
}

### gui.impl.battle.death_cam.death_cam_hud_view.DeathCamHudViewModel.setShellCaliber

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.death_cam.death_cam_hud_view.DeathCamHudViewModel"
}

### gui.impl.battle.death_cam.death_cam_hud_view.DeathCamHudViewModel.setShellDamageBasic

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.death_cam.death_cam_hud_view.DeathCamHudViewModel"
}

### gui.impl.battle.death_cam.death_cam_hud_view.DeathCamHudViewModel.setShellDamageBurst

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.death_cam.death_cam_hud_view.DeathCamHudViewModel"
}

### gui.impl.battle.death_cam.death_cam_hud_view.DeathCamHudViewModel.setShellDamageEffective

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.death_cam.death_cam_hud_view.DeathCamHudViewModel"
}

### gui.impl.battle.death_cam.death_cam_hud_view.DeathCamHudViewModel.setShellDamageLossDistance

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.death_cam.death_cam_hud_view.DeathCamHudViewModel"
}

### gui.impl.battle.death_cam.death_cam_hud_view.DeathCamHudViewModel.setShellDamageLossProtectionHe

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.death_cam.death_cam_hud_view.DeathCamHudViewModel"
}

### gui.impl.battle.death_cam.death_cam_hud_view.DeathCamHudViewModel.setShellDamageLossProtectionSpallLiner

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.death_cam.death_cam_hud_view.DeathCamHudViewModel"
}

### gui.impl.battle.death_cam.death_cam_hud_view.DeathCamHudViewModel.setShellDamageRandomizationFactor

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.death_cam.death_cam_hud_view.DeathCamHudViewModel"
}

### gui.impl.battle.death_cam.death_cam_hud_view.DeathCamHudViewModel.setShellIcon

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.death_cam.death_cam_hud_view.DeathCamHudViewModel"
}

### gui.impl.battle.death_cam.death_cam_hud_view.DeathCamHudViewModel.setShellPenetrationBasic

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.death_cam.death_cam_hud_view.DeathCamHudViewModel"
}

### gui.impl.battle.death_cam.death_cam_hud_view.DeathCamHudViewModel.setShellPenetrationEffective

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.death_cam.death_cam_hud_view.DeathCamHudViewModel"
}

### gui.impl.battle.death_cam.death_cam_hud_view.DeathCamHudViewModel.setShellType

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.death_cam.death_cam_hud_view.DeathCamHudViewModel"
}

### gui.impl.battle.death_cam.death_cam_hud_view.DeathCamHudViewModel.setShellVelocityBasic

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.death_cam.death_cam_hud_view.DeathCamHudViewModel"
}

### gui.impl.battle.death_cam.death_cam_hud_view.DeathCamHudViewModel.setShootDistance

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.death_cam.death_cam_hud_view.DeathCamHudViewModel"
}

### gui.impl.battle.death_cam.death_cam_hud_view.DeathCamMarkerView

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

### gui.impl.battle.death_cam.death_cam_hud_view.DeathCamMarkerView._DeathCamMarkerView__addListeners

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.death_cam.death_cam_hud_view.DeathCamMarkerView"
}

### gui.impl.battle.death_cam.death_cam_hud_view.DeathCamMarkerView._DeathCamMarkerView__getCaliberMarkerPositions

- Kind: method
- Signature: (self, markerData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.death_cam.death_cam_hud_view.DeathCamMarkerView"
}

### gui.impl.battle.death_cam.death_cam_hud_view.DeathCamMarkerView._DeathCamMarkerView__getMechanicShotModeIcon

- Kind: method
- Signature: (attackerMechanicInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.death_cam.death_cam_hud_view.DeathCamMarkerView"
}

### gui.impl.battle.death_cam.death_cam_hud_view.DeathCamMarkerView._DeathCamMarkerView__hideMarker

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.death_cam.death_cam_hud_view.DeathCamMarkerView"
}

### gui.impl.battle.death_cam.death_cam_hud_view.DeathCamMarkerView._DeathCamMarkerView__initializeModel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.death_cam.death_cam_hud_view.DeathCamMarkerView"
}

### gui.impl.battle.death_cam.death_cam_hud_view.DeathCamMarkerView._DeathCamMarkerView__isSimplifiedView

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.death_cam.death_cam_hud_view.DeathCamMarkerView"
}

### gui.impl.battle.death_cam.death_cam_hud_view.DeathCamMarkerView._DeathCamMarkerView__onKillCamStateChanged

- Kind: method
- Signature: (self, killCamState, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.death_cam.death_cam_hud_view.DeathCamMarkerView"
}

### gui.impl.battle.death_cam.death_cam_hud_view.DeathCamMarkerView._DeathCamMarkerView__onMarkerDisplayChanged

- Kind: method
- Signature: (self, markerType, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.death_cam.death_cam_hud_view.DeathCamMarkerView"
}

### gui.impl.battle.death_cam.death_cam_hud_view.DeathCamMarkerView._DeathCamMarkerView__removeListeners

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.death_cam.death_cam_hud_view.DeathCamMarkerView"
}

### gui.impl.battle.death_cam.death_cam_hud_view.DeathCamMarkerView._DeathCamMarkerView__showDistanceMarker

- Kind: method
- Signature: (self, distanceMarkerData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.death_cam.death_cam_hud_view.DeathCamMarkerView"
}

### gui.impl.battle.death_cam.death_cam_hud_view.DeathCamMarkerView._DeathCamMarkerView__showGunMarker

- Kind: method
- Signature: (self, gunMarkerData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.death_cam.death_cam_hud_view.DeathCamMarkerView"
}

### gui.impl.battle.death_cam.death_cam_hud_view.DeathCamMarkerView._DeathCamMarkerView__showImpactMarker

- Kind: method
- Signature: (self, impactMarkerData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.death_cam.death_cam_hud_view.DeathCamMarkerView"
}

### gui.impl.battle.death_cam.death_cam_hud_view.DeathCamMarkerView._DeathCamMarkerView__showMarker

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.death_cam.death_cam_hud_view.DeathCamMarkerView"
}

### gui.impl.battle.death_cam.death_cam_hud_view.DeathCamMarkerView._DeathCamMarkerView__updateDistanceMarkerModel

- Kind: method
- Signature: (self, distanceMarkerData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.death_cam.death_cam_hud_view.DeathCamMarkerView"
}

### gui.impl.battle.death_cam.death_cam_hud_view.DeathCamMarkerView._DeathCamMarkerView__updateDistanceMarkerParameters

- Kind: method
- Signature: (self, projectileData, shellType, isAttackerSpotted, attackerMechanicInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.death_cam.death_cam_hud_view.DeathCamMarkerView"
}

### gui.impl.battle.death_cam.death_cam_hud_view.DeathCamMarkerView._DeathCamMarkerView__updateGunMarkerModel

- Kind: method
- Signature: (self, phaseDuration, projectileData, shellType, attackerMechanicInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.death_cam.death_cam_hud_view.DeathCamMarkerView"
}

### gui.impl.battle.death_cam.death_cam_hud_view.DeathCamMarkerView._DeathCamMarkerView__updateGunMarkerParameters

- Kind: method
- Signature: (self, projectileData, shellType, attackerMechanicInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.death_cam.death_cam_hud_view.DeathCamMarkerView"
}

### gui.impl.battle.death_cam.death_cam_hud_view.DeathCamMarkerView._DeathCamMarkerView__updateImpactMarkerModel

- Kind: method
- Signature: (self, phaseDuration, projectileData, relativeArmor, shellKind, causeOfDeath)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.death_cam.death_cam_hud_view.DeathCamMarkerView"
}

### gui.impl.battle.death_cam.death_cam_hud_view.DeathCamMarkerView._DeathCamMarkerView__updateImpactMarkerParameters

- Kind: method
- Signature: (self, projectileData, relativeArmor, shellKind, causeOfDeath)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.death_cam.death_cam_hud_view.DeathCamMarkerView"
}

### gui.impl.battle.death_cam.death_cam_hud_view.DeathCamMarkerView._DeathCamMarkerView__updateMarkerPosition

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.death_cam.death_cam_hud_view.DeathCamMarkerView"
}

### gui.impl.battle.death_cam.death_cam_hud_view.DeathCamMarkerView._DeathCamMarkerView__updateViewModelSettings

- Kind: method
- Signature: (self, phase, phaseTimePassed, phaseDuration, isVisible)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.death_cam.death_cam_hud_view.DeathCamMarkerView"
}

### gui.impl.battle.death_cam.death_cam_hud_view.DeathCamMarkerView.finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.death_cam.death_cam_hud_view.DeathCamMarkerView"
}

### gui.impl.battle.death_cam.death_cam_hud_view.DeathCamMarkerView.initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.death_cam.death_cam_hud_view.DeathCamMarkerView"
}

### gui.impl.battle.death_cam.death_cam_hud_view.DeathCamMarkerView.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.battle.death_cam.death_cam_hud_view.DeathCamMarkerView"
}

### gui.impl.battle.death_cam.death_cam_hud_view.DeathCamUIView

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

### gui.impl.battle.death_cam.death_cam_hud_view.DeathCamUIView._DeathCamUIView__barsVisibility

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.death_cam.death_cam_hud_view.DeathCamUIView"
}

### gui.impl.battle.death_cam.death_cam_hud_view.DeathCamUIView._DeathCamUIView__onKillCamStateChanged

- Kind: method
- Signature: (self, killCamState, totalSceneDuration)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.death_cam.death_cam_hud_view.DeathCamUIView"
}

### gui.impl.battle.death_cam.death_cam_hud_view.DeathCamUIView._DeathCamUIView__onMarkerDisplayChanged

- Kind: method
- Signature: (self, markerType, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.death_cam.death_cam_hud_view.DeathCamUIView"
}

### gui.impl.battle.death_cam.death_cam_hud_view.DeathCamUIView._DeathCamUIView__triggerFinalPhase

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.death_cam.death_cam_hud_view.DeathCamUIView"
}

### gui.impl.battle.death_cam.death_cam_hud_view.DeathCamUIView.finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.death_cam.death_cam_hud_view.DeathCamUIView"
}

### gui.impl.battle.death_cam.death_cam_hud_view.DeathCamUIView.initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.death_cam.death_cam_hud_view.DeathCamUIView"
}

### gui.impl.battle.death_cam.death_cam_hud_view.DeathCamUIView.resetDisplay

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.death_cam.death_cam_hud_view.DeathCamUIView"
}

### gui.impl.battle.death_cam.death_cam_hud_view.DeathCamUIView.startDisplayTimer

- Kind: method
- Signature: (self, seconds)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.death_cam.death_cam_hud_view.DeathCamUIView"
}

### gui.impl.battle.death_cam.death_cam_hud_view.DeathCamUIView.updatePauseText

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.death_cam.death_cam_hud_view.DeathCamUIView"
}

### gui.impl.battle.death_cam.death_cam_hud_view.DeathCamUIView.updateTimerCallback

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.death_cam.death_cam_hud_view.DeathCamUIView"
}

### gui.impl.battle.death_cam.death_cam_hud_view.DeathCamUIView.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.battle.death_cam.death_cam_hud_view.DeathCamUIView"
}

### gui.impl.battle.death_cam.death_cam_hud_view.List

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 20, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_generic_negative_cache", 
    "_abc_generic_negative_cache_version", 
    "_abc_registry", 
    "_gorg"
  ], 
  "bases": [
    "__builtin__.list", 
    "typing.MutableSequence"
  ]
}

### gui.impl.battle.death_cam.death_cam_hud_view.ViewFlags

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "LOBBY_SUB_VIEW", 
    "LOBBY_TOP_SUB_VIEW", 
    "MAIN_VIEW", 
    "OLD_STYLE_VIEW", 
    "POP_OVER_DECORATOR", 
    "VIEW", 
    "VIEW_TYPE_MASK", 
    "WINDOW_DECORATOR", 
    "getViewType"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### gui.impl.battle.death_cam.death_cam_hud_view.ViewFlags.getViewType

- Kind: method
- Signature: (cls, flags)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.death_cam.death_cam_hud_view.ViewFlags"
}

### gui.impl.battle.death_cam.death_cam_hud_view.ViewImpl

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 23, 
  "attribute_names": [
    "_ViewImpl__createAdvancedTooltipContentWindow", 
    "_ViewImpl__createBackportPopOverContent", 
    "_ViewImpl__createSpecialTooltipContentWindow", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_finalize", 
    "_getPopOverLayer", 
    "_onLoading", 
    "createContextMenu", 
    "createContextMenuContent", 
    "createPopOver", 
    "createPopOverContent", 
    "createToolTip", 
    "createToolTipContent", 
    "gui", 
    "prepareBackportPopOverArgs", 
    "prepareBackportTooltipArgs"
  ], 
  "bases": [
    "frameworks.wulf.view.view.View", 
    "helpers.events_handler.EventsHandler", 
    "py2to3.patched_typing.Generic"
  ]
}

### gui.impl.battle.death_cam.death_cam_hud_view.ViewImpl._ViewImpl__createAdvancedTooltipContentWindow

- Kind: method
- Signature: (self, event, parentWindow)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.death_cam.death_cam_hud_view.ViewImpl"
}

### gui.impl.battle.death_cam.death_cam_hud_view.ViewImpl._ViewImpl__createBackportPopOverContent

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.death_cam.death_cam_hud_view.ViewImpl"
}

### gui.impl.battle.death_cam.death_cam_hud_view.ViewImpl._ViewImpl__createSpecialTooltipContentWindow

- Kind: method
- Signature: (self, event, parentWindow)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.death_cam.death_cam_hud_view.ViewImpl"
}

### gui.impl.battle.death_cam.death_cam_hud_view.ViewImpl._finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.death_cam.death_cam_hud_view.ViewImpl"
}

### gui.impl.battle.death_cam.death_cam_hud_view.ViewImpl._getPopOverLayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.death_cam.death_cam_hud_view.ViewImpl"
}

### gui.impl.battle.death_cam.death_cam_hud_view.ViewImpl._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.death_cam.death_cam_hud_view.ViewImpl"
}

### gui.impl.battle.death_cam.death_cam_hud_view.ViewImpl.createContextMenu

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.death_cam.death_cam_hud_view.ViewImpl"
}

### gui.impl.battle.death_cam.death_cam_hud_view.ViewImpl.createContextMenuContent

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.death_cam.death_cam_hud_view.ViewImpl"
}

### gui.impl.battle.death_cam.death_cam_hud_view.ViewImpl.createPopOver

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.death_cam.death_cam_hud_view.ViewImpl"
}

### gui.impl.battle.death_cam.death_cam_hud_view.ViewImpl.createPopOverContent

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.death_cam.death_cam_hud_view.ViewImpl"
}

### gui.impl.battle.death_cam.death_cam_hud_view.ViewImpl.createToolTip

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.death_cam.death_cam_hud_view.ViewImpl"
}

### gui.impl.battle.death_cam.death_cam_hud_view.ViewImpl.createToolTipContent

- Kind: method
- Signature: (self, event, contentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.death_cam.death_cam_hud_view.ViewImpl"
}

### gui.impl.battle.death_cam.death_cam_hud_view.ViewImpl.prepareBackportPopOverArgs

- Kind: method
- Signature: (self, args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.death_cam.death_cam_hud_view.ViewImpl"
}

### gui.impl.battle.death_cam.death_cam_hud_view.ViewImpl.prepareBackportTooltipArgs

- Kind: method
- Signature: (self, args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.death_cam.death_cam_hud_view.ViewImpl"
}

### gui.impl.battle.death_cam.death_cam_hud_view.ViewSettings

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 18, 
  "attribute_names": [
    "_ViewSettings__proxy", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "args", 
    "clear", 
    "flags", 
    "kwargs", 
    "layoutID", 
    "model", 
    "proxy", 
    "sharedLayoutID"
  ], 
  "bases": [
    "py2to3.patched_typing.Generic"
  ]
}

### gui.impl.battle.death_cam.death_cam_hud_view.ViewSettings.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.death_cam.death_cam_hud_view.ViewSettings"
}

### gui.impl.battle.death_cam.death_cam_hud_view.ViewSettings.flags

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.battle.death_cam.death_cam_hud_view.ViewSettings"
}

### gui.impl.battle.death_cam.death_cam_hud_view.ViewSettings.layoutID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.battle.death_cam.death_cam_hud_view.ViewSettings"
}

### gui.impl.battle.death_cam.death_cam_hud_view.ViewSettings.model

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.battle.death_cam.death_cam_hud_view.ViewSettings"
}

### gui.impl.battle.death_cam.death_cam_hud_view.ViewSettings.proxy

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.battle.death_cam.death_cam_hud_view.ViewSettings"
}

### gui.impl.battle.death_cam.death_cam_hud_view.ViewSettings.sharedLayoutID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.battle.death_cam.death_cam_hud_view.ViewSettings"
}

### gui.impl.battle.death_cam.death_cam_hud_view._logger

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

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- gui.impl.battle.death_cam.death_cam_hud_view.DeathCamHudViewModel — DECLARES_METHOD → gui.impl.battle.death_cam.death_cam_hud_view.DeathCamHudViewModel._initialize (Runtime class dictionary)
- gui.impl.battle.death_cam.death_cam_hud_view.DeathCamHudViewModel — DECLARES_METHOD → gui.impl.battle.death_cam.death_cam_hud_view.DeathCamHudViewModel.getAngleFailure (Runtime class dictionary)
- gui.impl.battle.death_cam.death_cam_hud_view.DeathCamHudViewModel — DECLARES_METHOD → gui.impl.battle.death_cam.death_cam_hud_view.DeathCamHudViewModel.getAngleImpact (Runtime class dictionary)
- gui.impl.battle.death_cam.death_cam_hud_view.DeathCamHudViewModel — DECLARES_METHOD → gui.impl.battle.death_cam.death_cam_hud_view.DeathCamHudViewModel.getAngleRicochet (Runtime class dictionary)
- gui.impl.battle.death_cam.death_cam_hud_view.DeathCamHudViewModel — DECLARES_METHOD → gui.impl.battle.death_cam.death_cam_hud_view.DeathCamHudViewModel.getArmorNominal (Runtime class dictionary)
- gui.impl.battle.death_cam.death_cam_hud_view.DeathCamHudViewModel — DECLARES_METHOD → gui.impl.battle.death_cam.death_cam_hud_view.DeathCamHudViewModel.getArmorRelative (Runtime class dictionary)
- gui.impl.battle.death_cam.death_cam_hud_view.DeathCamHudViewModel — DECLARES_METHOD → gui.impl.battle.death_cam.death_cam_hud_view.DeathCamHudViewModel.getCaliberRule (Runtime class dictionary)
- gui.impl.battle.death_cam.death_cam_hud_view.DeathCamHudViewModel — DECLARES_METHOD → gui.impl.battle.death_cam.death_cam_hud_view.DeathCamHudViewModel.getDamageDistanceModifier (Runtime class dictionary)
- gui.impl.battle.death_cam.death_cam_hud_view.DeathCamHudViewModel — DECLARES_METHOD → gui.impl.battle.death_cam.death_cam_hud_view.DeathCamHudViewModel.getDeathReason (Runtime class dictionary)
- gui.impl.battle.death_cam.death_cam_hud_view.DeathCamHudViewModel — DECLARES_METHOD → gui.impl.battle.death_cam.death_cam_hud_view.DeathCamHudViewModel.getHasDistanceFalloff (Runtime class dictionary)
- gui.impl.battle.death_cam.death_cam_hud_view.DeathCamHudViewModel — DECLARES_METHOD → gui.impl.battle.death_cam.death_cam_hud_view.DeathCamHudViewModel.getHudType (Runtime class dictionary)
- gui.impl.battle.death_cam.death_cam_hud_view.DeathCamHudViewModel — DECLARES_METHOD → gui.impl.battle.death_cam.death_cam_hud_view.DeathCamHudViewModel.getImpactMode (Runtime class dictionary)
- gui.impl.battle.death_cam.death_cam_hud_view.DeathCamHudViewModel — DECLARES_METHOD → gui.impl.battle.death_cam.death_cam_hud_view.DeathCamHudViewModel.getIsAdvanced (Runtime class dictionary)
- gui.impl.battle.death_cam.death_cam_hud_view.DeathCamHudViewModel — DECLARES_METHOD → gui.impl.battle.death_cam.death_cam_hud_view.DeathCamHudViewModel.getIsKillerUnspotted (Runtime class dictionary)
- gui.impl.battle.death_cam.death_cam_hud_view.DeathCamHudViewModel — DECLARES_METHOD → gui.impl.battle.death_cam.death_cam_hud_view.DeathCamHudViewModel.getIsMarkerVisible (Runtime class dictionary)
- gui.impl.battle.death_cam.death_cam_hud_view.DeathCamHudViewModel — DECLARES_METHOD → gui.impl.battle.death_cam.death_cam_hud_view.DeathCamHudViewModel.getIsSimplified (Runtime class dictionary)
- gui.impl.battle.death_cam.death_cam_hud_view.DeathCamHudViewModel — DECLARES_METHOD → gui.impl.battle.death_cam.death_cam_hud_view.DeathCamHudViewModel.getMarkerType (Runtime class dictionary)
- gui.impl.battle.death_cam.death_cam_hud_view.DeathCamHudViewModel — DECLARES_METHOD → gui.impl.battle.death_cam.death_cam_hud_view.DeathCamHudViewModel.getModeShellIcon (Runtime class dictionary)
- gui.impl.battle.death_cam.death_cam_hud_view.DeathCamHudViewModel — DECLARES_METHOD → gui.impl.battle.death_cam.death_cam_hud_view.DeathCamHudViewModel.getPhase (Runtime class dictionary)
- gui.impl.battle.death_cam.death_cam_hud_view.DeathCamHudViewModel — DECLARES_METHOD → gui.impl.battle.death_cam.death_cam_hud_view.DeathCamHudViewModel.getPhaseDuration (Runtime class dictionary)
- gui.impl.battle.death_cam.death_cam_hud_view.DeathCamHudViewModel — DECLARES_METHOD → gui.impl.battle.death_cam.death_cam_hud_view.DeathCamHudViewModel.getPhaseTimePassed (Runtime class dictionary)
- gui.impl.battle.death_cam.death_cam_hud_view.DeathCamHudViewModel — DECLARES_METHOD → gui.impl.battle.death_cam.death_cam_hud_view.DeathCamHudViewModel.getShellArmorAngleGain (Runtime class dictionary)
- gui.impl.battle.death_cam.death_cam_hud_view.DeathCamHudViewModel — DECLARES_METHOD → gui.impl.battle.death_cam.death_cam_hud_view.DeathCamHudViewModel.getShellCaliber (Runtime class dictionary)
- gui.impl.battle.death_cam.death_cam_hud_view.DeathCamHudViewModel — DECLARES_METHOD → gui.impl.battle.death_cam.death_cam_hud_view.DeathCamHudViewModel.getShellDamageBasic (Runtime class dictionary)
- gui.impl.battle.death_cam.death_cam_hud_view.DeathCamHudViewModel — DECLARES_METHOD → gui.impl.battle.death_cam.death_cam_hud_view.DeathCamHudViewModel.getShellDamageBurst (Runtime class dictionary)
- gui.impl.battle.death_cam.death_cam_hud_view.DeathCamHudViewModel — DECLARES_METHOD → gui.impl.battle.death_cam.death_cam_hud_view.DeathCamHudViewModel.getShellDamageEffective (Runtime class dictionary)
- gui.impl.battle.death_cam.death_cam_hud_view.DeathCamHudViewModel — DECLARES_METHOD → gui.impl.battle.death_cam.death_cam_hud_view.DeathCamHudViewModel.getShellDamageLossDistance (Runtime class dictionary)
- gui.impl.battle.death_cam.death_cam_hud_view.DeathCamHudViewModel — DECLARES_METHOD → gui.impl.battle.death_cam.death_cam_hud_view.DeathCamHudViewModel.getShellDamageLossProtectionHe (Runtime class dictionary)
- gui.impl.battle.death_cam.death_cam_hud_view.DeathCamHudViewModel — DECLARES_METHOD → gui.impl.battle.death_cam.death_cam_hud_view.DeathCamHudViewModel.getShellDamageLossProtectionSpallLiner (Runtime class dictionary)
- gui.impl.battle.death_cam.death_cam_hud_view.DeathCamHudViewModel — DECLARES_METHOD → gui.impl.battle.death_cam.death_cam_hud_view.DeathCamHudViewModel.getShellDamageRandomizationFactor (Runtime class dictionary)
- gui.impl.battle.death_cam.death_cam_hud_view.DeathCamHudViewModel — DECLARES_METHOD → gui.impl.battle.death_cam.death_cam_hud_view.DeathCamHudViewModel.getShellIcon (Runtime class dictionary)
- gui.impl.battle.death_cam.death_cam_hud_view.DeathCamHudViewModel — DECLARES_METHOD → gui.impl.battle.death_cam.death_cam_hud_view.DeathCamHudViewModel.getShellPenetrationBasic (Runtime class dictionary)
- gui.impl.battle.death_cam.death_cam_hud_view.DeathCamHudViewModel — DECLARES_METHOD → gui.impl.battle.death_cam.death_cam_hud_view.DeathCamHudViewModel.getShellPenetrationEffective (Runtime class dictionary)
- gui.impl.battle.death_cam.death_cam_hud_view.DeathCamHudViewModel — DECLARES_METHOD → gui.impl.battle.death_cam.death_cam_hud_view.DeathCamHudViewModel.getShellType (Runtime class dictionary)
- gui.impl.battle.death_cam.death_cam_hud_view.DeathCamHudViewModel — DECLARES_METHOD → gui.impl.battle.death_cam.death_cam_hud_view.DeathCamHudViewModel.getShellVelocityBasic (Runtime class dictionary)
- gui.impl.battle.death_cam.death_cam_hud_view.DeathCamHudViewModel — DECLARES_METHOD → gui.impl.battle.death_cam.death_cam_hud_view.DeathCamHudViewModel.getShootDistance (Runtime class dictionary)
- gui.impl.battle.death_cam.death_cam_hud_view.DeathCamHudViewModel — DECLARES_METHOD → gui.impl.battle.death_cam.death_cam_hud_view.DeathCamHudViewModel.setAngleFailure (Runtime class dictionary)
- gui.impl.battle.death_cam.death_cam_hud_view.DeathCamHudViewModel — DECLARES_METHOD → gui.impl.battle.death_cam.death_cam_hud_view.DeathCamHudViewModel.setAngleImpact (Runtime class dictionary)
- gui.impl.battle.death_cam.death_cam_hud_view.DeathCamHudViewModel — DECLARES_METHOD → gui.impl.battle.death_cam.death_cam_hud_view.DeathCamHudViewModel.setAngleRicochet (Runtime class dictionary)
- gui.impl.battle.death_cam.death_cam_hud_view.DeathCamHudViewModel — DECLARES_METHOD → gui.impl.battle.death_cam.death_cam_hud_view.DeathCamHudViewModel.setArmorNominal (Runtime class dictionary)
- gui.impl.battle.death_cam.death_cam_hud_view.DeathCamHudViewModel — DECLARES_METHOD → gui.impl.battle.death_cam.death_cam_hud_view.DeathCamHudViewModel.setArmorRelative (Runtime class dictionary)
- gui.impl.battle.death_cam.death_cam_hud_view.DeathCamHudViewModel — DECLARES_METHOD → gui.impl.battle.death_cam.death_cam_hud_view.DeathCamHudViewModel.setCaliberRule (Runtime class dictionary)
- gui.impl.battle.death_cam.death_cam_hud_view.DeathCamHudViewModel — DECLARES_METHOD → gui.impl.battle.death_cam.death_cam_hud_view.DeathCamHudViewModel.setDamageDistanceModifier (Runtime class dictionary)
- gui.impl.battle.death_cam.death_cam_hud_view.DeathCamHudViewModel — DECLARES_METHOD → gui.impl.battle.death_cam.death_cam_hud_view.DeathCamHudViewModel.setDeathReason (Runtime class dictionary)
- gui.impl.battle.death_cam.death_cam_hud_view.DeathCamHudViewModel — DECLARES_METHOD → gui.impl.battle.death_cam.death_cam_hud_view.DeathCamHudViewModel.setHasDistanceFalloff (Runtime class dictionary)
- gui.impl.battle.death_cam.death_cam_hud_view.DeathCamHudViewModel — DECLARES_METHOD → gui.impl.battle.death_cam.death_cam_hud_view.DeathCamHudViewModel.setImpactMode (Runtime class dictionary)
- gui.impl.battle.death_cam.death_cam_hud_view.DeathCamHudViewModel — DECLARES_METHOD → gui.impl.battle.death_cam.death_cam_hud_view.DeathCamHudViewModel.setIsAdvanced (Runtime class dictionary)
- gui.impl.battle.death_cam.death_cam_hud_view.DeathCamHudViewModel — DECLARES_METHOD → gui.impl.battle.death_cam.death_cam_hud_view.DeathCamHudViewModel.setIsKillerUnspotted (Runtime class dictionary)
- gui.impl.battle.death_cam.death_cam_hud_view.DeathCamHudViewModel — DECLARES_METHOD → gui.impl.battle.death_cam.death_cam_hud_view.DeathCamHudViewModel.setIsMarkerVisible (Runtime class dictionary)
- gui.impl.battle.death_cam.death_cam_hud_view.DeathCamHudViewModel — DECLARES_METHOD → gui.impl.battle.death_cam.death_cam_hud_view.DeathCamHudViewModel.setIsSimplified (Runtime class dictionary)
- gui.impl.battle.death_cam.death_cam_hud_view.DeathCamHudViewModel — DECLARES_METHOD → gui.impl.battle.death_cam.death_cam_hud_view.DeathCamHudViewModel.setModeShellIcon (Runtime class dictionary)
- gui.impl.battle.death_cam.death_cam_hud_view.DeathCamHudViewModel — DECLARES_METHOD → gui.impl.battle.death_cam.death_cam_hud_view.DeathCamHudViewModel.setPhase (Runtime class dictionary)
- gui.impl.battle.death_cam.death_cam_hud_view.DeathCamHudViewModel — DECLARES_METHOD → gui.impl.battle.death_cam.death_cam_hud_view.DeathCamHudViewModel.setPhaseDuration (Runtime class dictionary)
- gui.impl.battle.death_cam.death_cam_hud_view.DeathCamHudViewModel — DECLARES_METHOD → gui.impl.battle.death_cam.death_cam_hud_view.DeathCamHudViewModel.setPhaseTimePassed (Runtime class dictionary)
- gui.impl.battle.death_cam.death_cam_hud_view.DeathCamHudViewModel — DECLARES_METHOD → gui.impl.battle.death_cam.death_cam_hud_view.DeathCamHudViewModel.setShellArmorAngleGain (Runtime class dictionary)
- gui.impl.battle.death_cam.death_cam_hud_view.DeathCamHudViewModel — DECLARES_METHOD → gui.impl.battle.death_cam.death_cam_hud_view.DeathCamHudViewModel.setShellCaliber (Runtime class dictionary)
- gui.impl.battle.death_cam.death_cam_hud_view.DeathCamHudViewModel — DECLARES_METHOD → gui.impl.battle.death_cam.death_cam_hud_view.DeathCamHudViewModel.setShellDamageBasic (Runtime class dictionary)
- gui.impl.battle.death_cam.death_cam_hud_view.DeathCamHudViewModel — DECLARES_METHOD → gui.impl.battle.death_cam.death_cam_hud_view.DeathCamHudViewModel.setShellDamageBurst (Runtime class dictionary)
- gui.impl.battle.death_cam.death_cam_hud_view.DeathCamHudViewModel — DECLARES_METHOD → gui.impl.battle.death_cam.death_cam_hud_view.DeathCamHudViewModel.setShellDamageEffective (Runtime class dictionary)
- gui.impl.battle.death_cam.death_cam_hud_view.DeathCamHudViewModel — DECLARES_METHOD → gui.impl.battle.death_cam.death_cam_hud_view.DeathCamHudViewModel.setShellDamageLossDistance (Runtime class dictionary)
- gui.impl.battle.death_cam.death_cam_hud_view.DeathCamHudViewModel — DECLARES_METHOD → gui.impl.battle.death_cam.death_cam_hud_view.DeathCamHudViewModel.setShellDamageLossProtectionHe (Runtime class dictionary)
- gui.impl.battle.death_cam.death_cam_hud_view.DeathCamHudViewModel — DECLARES_METHOD → gui.impl.battle.death_cam.death_cam_hud_view.DeathCamHudViewModel.setShellDamageLossProtectionSpallLiner (Runtime class dictionary)
- gui.impl.battle.death_cam.death_cam_hud_view.DeathCamHudViewModel — DECLARES_METHOD → gui.impl.battle.death_cam.death_cam_hud_view.DeathCamHudViewModel.setShellDamageRandomizationFactor (Runtime class dictionary)
- gui.impl.battle.death_cam.death_cam_hud_view.DeathCamHudViewModel — DECLARES_METHOD → gui.impl.battle.death_cam.death_cam_hud_view.DeathCamHudViewModel.setShellIcon (Runtime class dictionary)
- gui.impl.battle.death_cam.death_cam_hud_view.DeathCamHudViewModel — DECLARES_METHOD → gui.impl.battle.death_cam.death_cam_hud_view.DeathCamHudViewModel.setShellPenetrationBasic (Runtime class dictionary)
- gui.impl.battle.death_cam.death_cam_hud_view.DeathCamHudViewModel — DECLARES_METHOD → gui.impl.battle.death_cam.death_cam_hud_view.DeathCamHudViewModel.setShellPenetrationEffective (Runtime class dictionary)
- gui.impl.battle.death_cam.death_cam_hud_view.DeathCamHudViewModel — DECLARES_METHOD → gui.impl.battle.death_cam.death_cam_hud_view.DeathCamHudViewModel.setShellType (Runtime class dictionary)
- gui.impl.battle.death_cam.death_cam_hud_view.DeathCamHudViewModel — DECLARES_METHOD → gui.impl.battle.death_cam.death_cam_hud_view.DeathCamHudViewModel.setShellVelocityBasic (Runtime class dictionary)
- gui.impl.battle.death_cam.death_cam_hud_view.DeathCamHudViewModel — DECLARES_METHOD → gui.impl.battle.death_cam.death_cam_hud_view.DeathCamHudViewModel.setShootDistance (Runtime class dictionary)
- gui.impl.battle.death_cam.death_cam_hud_view.DeathCamHudViewModel — DECLARES_PROPERTY → gui.impl.battle.death_cam.death_cam_hud_view.DeathCamHudViewModel.hud (Runtime property descriptor)
- gui.impl.battle.death_cam.death_cam_hud_view.DeathCamHudViewModel — DECLARES_PROPERTY → gui.impl.battle.death_cam.death_cam_hud_view.DeathCamHudViewModel.marker (Runtime property descriptor)
- gui.impl.battle.death_cam.death_cam_hud_view.DeathCamHudViewModel — INHERITS → frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.battle.death_cam.death_cam_hud_view.DeathCamHudView — DECLARES_METHOD → gui.impl.battle.death_cam.death_cam_hud_view.DeathCamHudView._finalize (Runtime class dictionary)
- gui.impl.battle.death_cam.death_cam_hud_view.DeathCamHudView — DECLARES_METHOD → gui.impl.battle.death_cam.death_cam_hud_view.DeathCamHudView._onLoading (Runtime class dictionary)
- gui.impl.battle.death_cam.death_cam_hud_view.DeathCamHudView — DECLARES_PROPERTY → gui.impl.battle.death_cam.death_cam_hud_view.DeathCamHudView.viewModel (Runtime property descriptor)
- gui.impl.battle.death_cam.death_cam_hud_view.DeathCamHudView — INHERITS → gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- gui.impl.battle.death_cam.death_cam_hud_view.DeathCamMarkerView — DECLARES_METHOD → gui.impl.battle.death_cam.death_cam_hud_view.DeathCamMarkerView._DeathCamMarkerView__addListeners (Runtime class dictionary)
- gui.impl.battle.death_cam.death_cam_hud_view.DeathCamMarkerView — DECLARES_METHOD → gui.impl.battle.death_cam.death_cam_hud_view.DeathCamMarkerView._DeathCamMarkerView__getCaliberMarkerPositions (Runtime class dictionary)
- gui.impl.battle.death_cam.death_cam_hud_view.DeathCamMarkerView — DECLARES_METHOD → gui.impl.battle.death_cam.death_cam_hud_view.DeathCamMarkerView._DeathCamMarkerView__getMechanicShotModeIcon (Runtime class dictionary)
- gui.impl.battle.death_cam.death_cam_hud_view.DeathCamMarkerView — DECLARES_METHOD → gui.impl.battle.death_cam.death_cam_hud_view.DeathCamMarkerView._DeathCamMarkerView__hideMarker (Runtime class dictionary)
- gui.impl.battle.death_cam.death_cam_hud_view.DeathCamMarkerView — DECLARES_METHOD → gui.impl.battle.death_cam.death_cam_hud_view.DeathCamMarkerView._DeathCamMarkerView__initializeModel (Runtime class dictionary)
- gui.impl.battle.death_cam.death_cam_hud_view.DeathCamMarkerView — DECLARES_METHOD → gui.impl.battle.death_cam.death_cam_hud_view.DeathCamMarkerView._DeathCamMarkerView__isSimplifiedView (Runtime class dictionary)
- gui.impl.battle.death_cam.death_cam_hud_view.DeathCamMarkerView — DECLARES_METHOD → gui.impl.battle.death_cam.death_cam_hud_view.DeathCamMarkerView._DeathCamMarkerView__onKillCamStateChanged (Runtime class dictionary)
- gui.impl.battle.death_cam.death_cam_hud_view.DeathCamMarkerView — DECLARES_METHOD → gui.impl.battle.death_cam.death_cam_hud_view.DeathCamMarkerView._DeathCamMarkerView__onMarkerDisplayChanged (Runtime class dictionary)
- gui.impl.battle.death_cam.death_cam_hud_view.DeathCamMarkerView — DECLARES_METHOD → gui.impl.battle.death_cam.death_cam_hud_view.DeathCamMarkerView._DeathCamMarkerView__removeListeners (Runtime class dictionary)
- gui.impl.battle.death_cam.death_cam_hud_view.DeathCamMarkerView — DECLARES_METHOD → gui.impl.battle.death_cam.death_cam_hud_view.DeathCamMarkerView._DeathCamMarkerView__showDistanceMarker (Runtime class dictionary)
- gui.impl.battle.death_cam.death_cam_hud_view.DeathCamMarkerView — DECLARES_METHOD → gui.impl.battle.death_cam.death_cam_hud_view.DeathCamMarkerView._DeathCamMarkerView__showGunMarker (Runtime class dictionary)
- gui.impl.battle.death_cam.death_cam_hud_view.DeathCamMarkerView — DECLARES_METHOD → gui.impl.battle.death_cam.death_cam_hud_view.DeathCamMarkerView._DeathCamMarkerView__showImpactMarker (Runtime class dictionary)
- gui.impl.battle.death_cam.death_cam_hud_view.DeathCamMarkerView — DECLARES_METHOD → gui.impl.battle.death_cam.death_cam_hud_view.DeathCamMarkerView._DeathCamMarkerView__showMarker (Runtime class dictionary)
- gui.impl.battle.death_cam.death_cam_hud_view.DeathCamMarkerView — DECLARES_METHOD → gui.impl.battle.death_cam.death_cam_hud_view.DeathCamMarkerView._DeathCamMarkerView__updateDistanceMarkerModel (Runtime class dictionary)
- gui.impl.battle.death_cam.death_cam_hud_view.DeathCamMarkerView — DECLARES_METHOD → gui.impl.battle.death_cam.death_cam_hud_view.DeathCamMarkerView._DeathCamMarkerView__updateDistanceMarkerParameters (Runtime class dictionary)
- gui.impl.battle.death_cam.death_cam_hud_view.DeathCamMarkerView — DECLARES_METHOD → gui.impl.battle.death_cam.death_cam_hud_view.DeathCamMarkerView._DeathCamMarkerView__updateGunMarkerModel (Runtime class dictionary)
- gui.impl.battle.death_cam.death_cam_hud_view.DeathCamMarkerView — DECLARES_METHOD → gui.impl.battle.death_cam.death_cam_hud_view.DeathCamMarkerView._DeathCamMarkerView__updateGunMarkerParameters (Runtime class dictionary)
- gui.impl.battle.death_cam.death_cam_hud_view.DeathCamMarkerView — DECLARES_METHOD → gui.impl.battle.death_cam.death_cam_hud_view.DeathCamMarkerView._DeathCamMarkerView__updateImpactMarkerModel (Runtime class dictionary)
- gui.impl.battle.death_cam.death_cam_hud_view.DeathCamMarkerView — DECLARES_METHOD → gui.impl.battle.death_cam.death_cam_hud_view.DeathCamMarkerView._DeathCamMarkerView__updateImpactMarkerParameters (Runtime class dictionary)
- gui.impl.battle.death_cam.death_cam_hud_view.DeathCamMarkerView — DECLARES_METHOD → gui.impl.battle.death_cam.death_cam_hud_view.DeathCamMarkerView._DeathCamMarkerView__updateMarkerPosition (Runtime class dictionary)
- gui.impl.battle.death_cam.death_cam_hud_view.DeathCamMarkerView — DECLARES_METHOD → gui.impl.battle.death_cam.death_cam_hud_view.DeathCamMarkerView._DeathCamMarkerView__updateViewModelSettings (Runtime class dictionary)
- gui.impl.battle.death_cam.death_cam_hud_view.DeathCamMarkerView — DECLARES_METHOD → gui.impl.battle.death_cam.death_cam_hud_view.DeathCamMarkerView.finalize (Runtime class dictionary)
- gui.impl.battle.death_cam.death_cam_hud_view.DeathCamMarkerView — DECLARES_METHOD → gui.impl.battle.death_cam.death_cam_hud_view.DeathCamMarkerView.initialize (Runtime class dictionary)
- gui.impl.battle.death_cam.death_cam_hud_view.DeathCamMarkerView — DECLARES_PROPERTY → gui.impl.battle.death_cam.death_cam_hud_view.DeathCamMarkerView.viewModel (Runtime property descriptor)
- gui.impl.battle.death_cam.death_cam_hud_view.DeathCamMarkerView — INHERITS → frameworks.wulf.view.submodel_presenter.SubModelPresenter (Runtime class __bases__)
- gui.impl.battle.death_cam.death_cam_hud_view.DeathCamMarkerView — INHERITS → gui.prb_control.entities.listener.IGlobalListener (Runtime class __bases__)
- gui.impl.battle.death_cam.death_cam_hud_view.DeathCamUIView — DECLARES_METHOD → gui.impl.battle.death_cam.death_cam_hud_view.DeathCamUIView._DeathCamUIView__barsVisibility (Runtime class dictionary)
- gui.impl.battle.death_cam.death_cam_hud_view.DeathCamUIView — DECLARES_METHOD → gui.impl.battle.death_cam.death_cam_hud_view.DeathCamUIView._DeathCamUIView__onKillCamStateChanged (Runtime class dictionary)
- gui.impl.battle.death_cam.death_cam_hud_view.DeathCamUIView — DECLARES_METHOD → gui.impl.battle.death_cam.death_cam_hud_view.DeathCamUIView._DeathCamUIView__onMarkerDisplayChanged (Runtime class dictionary)
- gui.impl.battle.death_cam.death_cam_hud_view.DeathCamUIView — DECLARES_METHOD → gui.impl.battle.death_cam.death_cam_hud_view.DeathCamUIView._DeathCamUIView__triggerFinalPhase (Runtime class dictionary)
- gui.impl.battle.death_cam.death_cam_hud_view.DeathCamUIView — DECLARES_METHOD → gui.impl.battle.death_cam.death_cam_hud_view.DeathCamUIView.finalize (Runtime class dictionary)
- gui.impl.battle.death_cam.death_cam_hud_view.DeathCamUIView — DECLARES_METHOD → gui.impl.battle.death_cam.death_cam_hud_view.DeathCamUIView.initialize (Runtime class dictionary)
- gui.impl.battle.death_cam.death_cam_hud_view.DeathCamUIView — DECLARES_METHOD → gui.impl.battle.death_cam.death_cam_hud_view.DeathCamUIView.resetDisplay (Runtime class dictionary)
- gui.impl.battle.death_cam.death_cam_hud_view.DeathCamUIView — DECLARES_METHOD → gui.impl.battle.death_cam.death_cam_hud_view.DeathCamUIView.startDisplayTimer (Runtime class dictionary)
- gui.impl.battle.death_cam.death_cam_hud_view.DeathCamUIView — DECLARES_METHOD → gui.impl.battle.death_cam.death_cam_hud_view.DeathCamUIView.updatePauseText (Runtime class dictionary)
- gui.impl.battle.death_cam.death_cam_hud_view.DeathCamUIView — DECLARES_METHOD → gui.impl.battle.death_cam.death_cam_hud_view.DeathCamUIView.updateTimerCallback (Runtime class dictionary)
- gui.impl.battle.death_cam.death_cam_hud_view.DeathCamUIView — DECLARES_PROPERTY → gui.impl.battle.death_cam.death_cam_hud_view.DeathCamUIView.viewModel (Runtime property descriptor)
- gui.impl.battle.death_cam.death_cam_hud_view.DeathCamUIView — INHERITS → frameworks.wulf.view.submodel_presenter.SubModelPresenter (Runtime class __bases__)
- gui.impl.battle.death_cam.death_cam_hud_view.List — INHERITS → __builtin__.list (Runtime class __bases__)
- gui.impl.battle.death_cam.death_cam_hud_view.List — INHERITS → typing.MutableSequence (Runtime class __bases__)
- gui.impl.battle.death_cam.death_cam_hud_view.ViewFlags — DECLARES_METHOD → gui.impl.battle.death_cam.death_cam_hud_view.ViewFlags.getViewType (Runtime class dictionary)
- gui.impl.battle.death_cam.death_cam_hud_view.ViewFlags — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.impl.battle.death_cam.death_cam_hud_view.ViewImpl — DECLARES_METHOD → gui.impl.battle.death_cam.death_cam_hud_view.ViewImpl._ViewImpl__createAdvancedTooltipContentWindow (Runtime class dictionary)
- gui.impl.battle.death_cam.death_cam_hud_view.ViewImpl — DECLARES_METHOD → gui.impl.battle.death_cam.death_cam_hud_view.ViewImpl._ViewImpl__createBackportPopOverContent (Runtime class dictionary)
- gui.impl.battle.death_cam.death_cam_hud_view.ViewImpl — DECLARES_METHOD → gui.impl.battle.death_cam.death_cam_hud_view.ViewImpl._ViewImpl__createSpecialTooltipContentWindow (Runtime class dictionary)
- gui.impl.battle.death_cam.death_cam_hud_view.ViewImpl — DECLARES_METHOD → gui.impl.battle.death_cam.death_cam_hud_view.ViewImpl._finalize (Runtime class dictionary)
- gui.impl.battle.death_cam.death_cam_hud_view.ViewImpl — DECLARES_METHOD → gui.impl.battle.death_cam.death_cam_hud_view.ViewImpl._getPopOverLayer (Runtime class dictionary)
- gui.impl.battle.death_cam.death_cam_hud_view.ViewImpl — DECLARES_METHOD → gui.impl.battle.death_cam.death_cam_hud_view.ViewImpl._onLoading (Runtime class dictionary)
- gui.impl.battle.death_cam.death_cam_hud_view.ViewImpl — DECLARES_METHOD → gui.impl.battle.death_cam.death_cam_hud_view.ViewImpl.createContextMenu (Runtime class dictionary)
- gui.impl.battle.death_cam.death_cam_hud_view.ViewImpl — DECLARES_METHOD → gui.impl.battle.death_cam.death_cam_hud_view.ViewImpl.createContextMenuContent (Runtime class dictionary)
- gui.impl.battle.death_cam.death_cam_hud_view.ViewImpl — DECLARES_METHOD → gui.impl.battle.death_cam.death_cam_hud_view.ViewImpl.createPopOver (Runtime class dictionary)
- gui.impl.battle.death_cam.death_cam_hud_view.ViewImpl — DECLARES_METHOD → gui.impl.battle.death_cam.death_cam_hud_view.ViewImpl.createPopOverContent (Runtime class dictionary)
- gui.impl.battle.death_cam.death_cam_hud_view.ViewImpl — DECLARES_METHOD → gui.impl.battle.death_cam.death_cam_hud_view.ViewImpl.createToolTip (Runtime class dictionary)
- gui.impl.battle.death_cam.death_cam_hud_view.ViewImpl — DECLARES_METHOD → gui.impl.battle.death_cam.death_cam_hud_view.ViewImpl.createToolTipContent (Runtime class dictionary)
- gui.impl.battle.death_cam.death_cam_hud_view.ViewImpl — DECLARES_METHOD → gui.impl.battle.death_cam.death_cam_hud_view.ViewImpl.prepareBackportPopOverArgs (Runtime class dictionary)
- gui.impl.battle.death_cam.death_cam_hud_view.ViewImpl — DECLARES_METHOD → gui.impl.battle.death_cam.death_cam_hud_view.ViewImpl.prepareBackportTooltipArgs (Runtime class dictionary)
- gui.impl.battle.death_cam.death_cam_hud_view.ViewImpl — INHERITS → frameworks.wulf.view.view.View (Runtime class __bases__)
- gui.impl.battle.death_cam.death_cam_hud_view.ViewImpl — INHERITS → helpers.events_handler.EventsHandler (Runtime class __bases__)
- gui.impl.battle.death_cam.death_cam_hud_view.ViewImpl — INHERITS → py2to3.patched_typing.Generic (Runtime class __bases__)
- gui.impl.battle.death_cam.death_cam_hud_view.ViewSettings — DECLARES_METHOD → gui.impl.battle.death_cam.death_cam_hud_view.ViewSettings.clear (Runtime class dictionary)
- gui.impl.battle.death_cam.death_cam_hud_view.ViewSettings — DECLARES_PROPERTY → gui.impl.battle.death_cam.death_cam_hud_view.ViewSettings.flags (Runtime property descriptor)
- gui.impl.battle.death_cam.death_cam_hud_view.ViewSettings — DECLARES_PROPERTY → gui.impl.battle.death_cam.death_cam_hud_view.ViewSettings.layoutID (Runtime property descriptor)
- gui.impl.battle.death_cam.death_cam_hud_view.ViewSettings — DECLARES_PROPERTY → gui.impl.battle.death_cam.death_cam_hud_view.ViewSettings.model (Runtime property descriptor)
- gui.impl.battle.death_cam.death_cam_hud_view.ViewSettings — DECLARES_PROPERTY → gui.impl.battle.death_cam.death_cam_hud_view.ViewSettings.proxy (Runtime property descriptor)
- gui.impl.battle.death_cam.death_cam_hud_view.ViewSettings — DECLARES_PROPERTY → gui.impl.battle.death_cam.death_cam_hud_view.ViewSettings.sharedLayoutID (Runtime property descriptor)
- gui.impl.battle.death_cam.death_cam_hud_view.ViewSettings — INHERITS → py2to3.patched_typing.Generic (Runtime class __bases__)
- gui.impl.battle.death_cam.death_cam_hud_view — EXPOSES_RUNTIME_INSTANCE → BWLogging.BWLogger (Instance found in module global namespace)
- gui.impl.battle.death_cam.death_cam_hud_view — IMPORTS → logging (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-12T22:47:32Z | runtime_introspection | Read-only REPL inventory: 140 symbols and 144 relationships.
