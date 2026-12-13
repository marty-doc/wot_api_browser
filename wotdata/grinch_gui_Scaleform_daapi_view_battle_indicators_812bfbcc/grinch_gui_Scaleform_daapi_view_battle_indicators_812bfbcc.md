# grinch.gui.Scaleform.daapi.view.battle.indicators runtime API

- Module: grinch.gui.Scaleform.daapi.view.battle.indicators
- Status: runtime_inspected
- Last researched (UTC): 2026-12-12T22:42:11Z
- Symbols: 17
- Resources: 0

## Runtime symbols

### grinch.gui.Scaleform.daapi.view.battle.indicators

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "GrinchDamageIndicator", 
    "HIT_INDICATOR_MAX_ON_SCREEN", 
    "_DamageIndicator", 
    "absolute_import", 
    "grinchCreateDamageIndicator"
  ]
}

### grinch.gui.Scaleform.daapi.view.battle.indicators.GrinchDamageIndicator

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "_DAMAGE_INDICATOR_SWF"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.indicators._DamageIndicator"
  ]
}

### grinch.gui.Scaleform.daapi.view.battle.indicators.HIT_INDICATOR_MAX_ON_SCREEN

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### grinch.gui.Scaleform.daapi.view.battle.indicators._DamageIndicator

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 28, 
  "attribute_names": [
    "_BEGIN_ANIMATION_DURATION", 
    "_BEGIN_ANIMATION_FRAMES", 
    "_DAMAGE_INDICATOR_ANIMATION_DURATION", 
    "_DAMAGE_INDICATOR_COMPONENT", 
    "_DAMAGE_INDICATOR_FRAME_RATE", 
    "_DAMAGE_INDICATOR_MC_NAME", 
    "_DAMAGE_INDICATOR_SWF", 
    "_DAMAGE_INDICATOR_SWF_SIZE", 
    "_DAMAGE_INDICATOR_TOTAL_FRAMES", 
    "_DEFAULT_DAMAGE_INDICATOR_TYPE", 
    "_DamageIndicator__onCrosshairPositionChanged", 
    "_DamageIndicator__onCrosshairViewChanged", 
    "_DamageIndicator__setMarkersScale", 
    "_DamageIndicator__setUpVOBuilderFactoryAndUpdateMethod", 
    "_getIndicatorType", 
    "destroy", 
    "getBeginAnimationDuration", 
    "getDuration", 
    "getHitType", 
    "hideHitDirection", 
    "invalidateSettings", 
    "sessionProvider", 
    "settingsCore", 
    "showHitDirection"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.indicators.DamageIndicatorMeta", 
    "gui.battle_control.controllers.hit_direction_ctrl.base.IHitIndicator"
  ]
}

### grinch.gui.Scaleform.daapi.view.battle.indicators._DamageIndicator._DamageIndicator__onCrosshairPositionChanged

- Kind: method
- Signature: (self, posX, posY)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.indicators._DamageIndicator"
}

### grinch.gui.Scaleform.daapi.view.battle.indicators._DamageIndicator._DamageIndicator__onCrosshairViewChanged

- Kind: method
- Signature: (self, viewID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.indicators._DamageIndicator"
}

### grinch.gui.Scaleform.daapi.view.battle.indicators._DamageIndicator._DamageIndicator__setMarkersScale

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.indicators._DamageIndicator"
}

### grinch.gui.Scaleform.daapi.view.battle.indicators._DamageIndicator._DamageIndicator__setUpVOBuilderFactoryAndUpdateMethod

- Kind: method
- Signature: (self, indicatorType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.indicators._DamageIndicator"
}

### grinch.gui.Scaleform.daapi.view.battle.indicators._DamageIndicator._getIndicatorType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.indicators._DamageIndicator"
}

### grinch.gui.Scaleform.daapi.view.battle.indicators._DamageIndicator.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.indicators._DamageIndicator"
}

### grinch.gui.Scaleform.daapi.view.battle.indicators._DamageIndicator.getBeginAnimationDuration

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.indicators._DamageIndicator"
}

### grinch.gui.Scaleform.daapi.view.battle.indicators._DamageIndicator.getDuration

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.indicators._DamageIndicator"
}

### grinch.gui.Scaleform.daapi.view.battle.indicators._DamageIndicator.getHitType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.indicators._DamageIndicator"
}

### grinch.gui.Scaleform.daapi.view.battle.indicators._DamageIndicator.hideHitDirection

- Kind: method
- Signature: (self, idx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.indicators._DamageIndicator"
}

### grinch.gui.Scaleform.daapi.view.battle.indicators._DamageIndicator.invalidateSettings

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.indicators._DamageIndicator"
}

### grinch.gui.Scaleform.daapi.view.battle.indicators._DamageIndicator.showHitDirection

- Kind: method
- Signature: (self, idx, hitData, timeLeft)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.indicators._DamageIndicator"
}

### grinch.gui.Scaleform.daapi.view.battle.indicators.grinchCreateDamageIndicator

- Kind: function
- Signature: ()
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

- grinch.gui.Scaleform.daapi.view.battle.indicators.GrinchDamageIndicator — INHERITS → gui.Scaleform.daapi.view.battle.shared.indicators._DamageIndicator (Runtime class __bases__)
- grinch.gui.Scaleform.daapi.view.battle.indicators._DamageIndicator — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.battle.indicators._DamageIndicator._DamageIndicator__onCrosshairPositionChanged (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.indicators._DamageIndicator — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.battle.indicators._DamageIndicator._DamageIndicator__onCrosshairViewChanged (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.indicators._DamageIndicator — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.battle.indicators._DamageIndicator._DamageIndicator__setMarkersScale (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.indicators._DamageIndicator — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.battle.indicators._DamageIndicator._DamageIndicator__setUpVOBuilderFactoryAndUpdateMethod (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.indicators._DamageIndicator — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.battle.indicators._DamageIndicator._getIndicatorType (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.indicators._DamageIndicator — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.battle.indicators._DamageIndicator.destroy (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.indicators._DamageIndicator — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.battle.indicators._DamageIndicator.getBeginAnimationDuration (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.indicators._DamageIndicator — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.battle.indicators._DamageIndicator.getDuration (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.indicators._DamageIndicator — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.battle.indicators._DamageIndicator.getHitType (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.indicators._DamageIndicator — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.battle.indicators._DamageIndicator.hideHitDirection (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.indicators._DamageIndicator — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.battle.indicators._DamageIndicator.invalidateSettings (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.indicators._DamageIndicator — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.battle.indicators._DamageIndicator.showHitDirection (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.indicators._DamageIndicator — INHERITS → gui.Scaleform.daapi.view.battle.shared.indicators.DamageIndicatorMeta (Runtime class __bases__)
- grinch.gui.Scaleform.daapi.view.battle.indicators._DamageIndicator — INHERITS → gui.battle_control.controllers.hit_direction_ctrl.base.IHitIndicator (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-12T22:42:11Z | runtime_introspection | Read-only REPL inventory: 17 symbols and 15 relationships.
