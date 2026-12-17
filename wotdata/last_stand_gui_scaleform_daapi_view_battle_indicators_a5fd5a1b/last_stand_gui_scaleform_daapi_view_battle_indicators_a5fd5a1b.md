# last_stand.gui.scaleform.daapi.view.battle.indicators runtime API

- Module: last_stand.gui.scaleform.daapi.view.battle.indicators
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T13:01:46Z
- Symbols: 29
- Resources: 0

## Runtime symbols

### last_stand.gui.scaleform.daapi.view.battle.indicators

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "HIT_INDICATOR_MAX_ON_SCREEN", 
    "LSDamageIndicator", 
    "LSSixthSenseIndicator", 
    "SixthSenseIndicator", 
    "_DamageIndicator", 
    "absolute_import", 
    "lsCreateDamageIndicator"
  ]
}

### last_stand.gui.scaleform.daapi.view.battle.indicators.HIT_INDICATOR_MAX_ON_SCREEN

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### last_stand.gui.scaleform.daapi.view.battle.indicators.LSDamageIndicator

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "_DAMAGE_INDICATOR_SWF"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.indicators._DamageIndicator"
  ]
}

### last_stand.gui.scaleform.daapi.view.battle.indicators.LSSixthSenseIndicator

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.indicators.SixthSenseIndicator"
  ]
}

### last_stand.gui.scaleform.daapi.view.battle.indicators.SixthSenseIndicator

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "_SixthSenseIndicator__onVehicleControlling", 
    "_SixthSenseIndicator__setBound", 
    "_SixthSenseIndicator__updateBinding", 
    "_dispose", 
    "_isSixthSenseEnabled", 
    "_populate", 
    "_sixthSense10sOriginalDispose", 
    "_sixthSense10sOriginalToggle", 
    "_sixthSenseToggle", 
    "getIndicatorTogglesByType", 
    "sessionProvider"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.meta.SixthSenseMeta.SixthSenseMeta", 
    "gui.battle_control.controllers.spotting_indicators_ctrl.ISpottingIndicator"
  ]
}

### last_stand.gui.scaleform.daapi.view.battle.indicators.SixthSenseIndicator._SixthSenseIndicator__onVehicleControlling

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.indicators.SixthSenseIndicator", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicle"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/indicators.py", 
    "first_line": 643, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.battle.indicators.SixthSenseIndicator._SixthSenseIndicator__setBound

- Kind: method
- Signature: (self, shouldBind)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.indicators.SixthSenseIndicator", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "shouldBind"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/indicators.py", 
    "first_line": 650, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.battle.indicators.SixthSenseIndicator._SixthSenseIndicator__updateBinding

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.indicators.SixthSenseIndicator", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/indicators.py", 
    "first_line": 647, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.battle.indicators.SixthSenseIndicator._dispose

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.indicators.SixthSenseIndicator", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "C:/Python27/Scripts/wotmod/mod_msixth_sense_10_seconds/mod_msixth_sense_10_seconds.py", 
    "first_line": 61, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.battle.indicators.SixthSenseIndicator._isSixthSenseEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.indicators.SixthSenseIndicator", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/indicators.py", 
    "first_line": 639, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.battle.indicators.SixthSenseIndicator._populate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.indicators.SixthSenseIndicator", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/indicators.py", 
    "first_line": 614, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.battle.indicators.SixthSenseIndicator._sixthSense10sOriginalDispose

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.indicators.SixthSenseIndicator", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/indicators.py", 
    "first_line": 622, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.battle.indicators.SixthSenseIndicator._sixthSense10sOriginalToggle

- Kind: method
- Signature: (self, isVisible, force)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.indicators.SixthSenseIndicator", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "isVisible", 
      "force"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/indicators.py", 
    "first_line": 631, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.battle.indicators.SixthSenseIndicator._sixthSenseToggle

- Kind: method
- Signature: (self, is_visible, force)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.indicators.SixthSenseIndicator", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "is_visible", 
      "force"
    ], 
    "code_flags": 3, 
    "defaults": [], 
    "filename": "C:/Python27/Scripts/wotmod/mod_msixth_sense_10_seconds/mod_msixth_sense_10_seconds.py", 
    "first_line": 34, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.battle.indicators.SixthSenseIndicator.getIndicatorTogglesByType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.indicators.SixthSenseIndicator", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/indicators.py", 
    "first_line": 603, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.battle.indicators._DamageIndicator

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 24, 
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

### last_stand.gui.scaleform.daapi.view.battle.indicators._DamageIndicator._DamageIndicator__onCrosshairPositionChanged

- Kind: method
- Signature: (self, posX, posY)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.indicators._DamageIndicator", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "posX", 
      "posY"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/indicators.py", 
    "first_line": 570, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.battle.indicators._DamageIndicator._DamageIndicator__onCrosshairViewChanged

- Kind: method
- Signature: (self, viewID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.indicators._DamageIndicator", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "viewID"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/indicators.py", 
    "first_line": 591, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.battle.indicators._DamageIndicator._DamageIndicator__setMarkersScale

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.indicators._DamageIndicator", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "scale"
    ], 
    "code_flags": 24643, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/indicators.py", 
    "first_line": 584, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.battle.indicators._DamageIndicator._DamageIndicator__setUpVOBuilderFactoryAndUpdateMethod

- Kind: method
- Signature: (self, indicatorType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.indicators._DamageIndicator", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "indicatorType"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/indicators.py", 
    "first_line": 573, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.battle.indicators._DamageIndicator._getIndicatorType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.indicators._DamageIndicator", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/indicators.py", 
    "first_line": 567, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.battle.indicators._DamageIndicator.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.indicators._DamageIndicator", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/indicators.py", 
    "first_line": 518, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.battle.indicators._DamageIndicator.getBeginAnimationDuration

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.indicators._DamageIndicator", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/indicators.py", 
    "first_line": 535, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.battle.indicators._DamageIndicator.getDuration

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.indicators._DamageIndicator", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/indicators.py", 
    "first_line": 532, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.battle.indicators._DamageIndicator.getHitType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.indicators._DamageIndicator", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/indicators.py", 
    "first_line": 515, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.battle.indicators._DamageIndicator.hideHitDirection

- Kind: method
- Signature: (self, idx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.indicators._DamageIndicator", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "idx"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/indicators.py", 
    "first_line": 564, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.battle.indicators._DamageIndicator.invalidateSettings

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.indicators._DamageIndicator", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "diff"
    ], 
    "code_flags": 24643, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/indicators.py", 
    "first_line": 538, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.battle.indicators._DamageIndicator.showHitDirection

- Kind: method
- Signature: (self, idx, hitData, timeLeft)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.indicators._DamageIndicator", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "idx", 
      "hitData", 
      "timeLeft"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/indicators.py", 
    "first_line": 553, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.battle.indicators.lsCreateDamageIndicator

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/scaleform/daapi/view/battle/indicators.py", 
    "first_line": 11, 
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

- last_stand.gui.scaleform.daapi.view.battle.indicators.LSDamageIndicator — INHERITS → gui.Scaleform.daapi.view.battle.shared.indicators._DamageIndicator (Runtime class __bases__)
- last_stand.gui.scaleform.daapi.view.battle.indicators.LSSixthSenseIndicator — INHERITS → gui.Scaleform.daapi.view.battle.shared.indicators.SixthSenseIndicator (Runtime class __bases__)
- last_stand.gui.scaleform.daapi.view.battle.indicators.SixthSenseIndicator — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.indicators.SixthSenseIndicator._SixthSenseIndicator__onVehicleControlling (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.indicators.SixthSenseIndicator — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.indicators.SixthSenseIndicator._SixthSenseIndicator__setBound (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.indicators.SixthSenseIndicator — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.indicators.SixthSenseIndicator._SixthSenseIndicator__updateBinding (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.indicators.SixthSenseIndicator — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.indicators.SixthSenseIndicator._dispose (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.indicators.SixthSenseIndicator — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.indicators.SixthSenseIndicator._isSixthSenseEnabled (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.indicators.SixthSenseIndicator — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.indicators.SixthSenseIndicator._populate (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.indicators.SixthSenseIndicator — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.indicators.SixthSenseIndicator._sixthSense10sOriginalDispose (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.indicators.SixthSenseIndicator — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.indicators.SixthSenseIndicator._sixthSense10sOriginalToggle (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.indicators.SixthSenseIndicator — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.indicators.SixthSenseIndicator._sixthSenseToggle (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.indicators.SixthSenseIndicator — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.indicators.SixthSenseIndicator.getIndicatorTogglesByType (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.indicators.SixthSenseIndicator — INHERITS → gui.Scaleform.daapi.view.meta.SixthSenseMeta.SixthSenseMeta (Runtime class __bases__)
- last_stand.gui.scaleform.daapi.view.battle.indicators.SixthSenseIndicator — INHERITS → gui.battle_control.controllers.spotting_indicators_ctrl.ISpottingIndicator (Runtime class __bases__)
- last_stand.gui.scaleform.daapi.view.battle.indicators._DamageIndicator — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.indicators._DamageIndicator._DamageIndicator__onCrosshairPositionChanged (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.indicators._DamageIndicator — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.indicators._DamageIndicator._DamageIndicator__onCrosshairViewChanged (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.indicators._DamageIndicator — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.indicators._DamageIndicator._DamageIndicator__setMarkersScale (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.indicators._DamageIndicator — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.indicators._DamageIndicator._DamageIndicator__setUpVOBuilderFactoryAndUpdateMethod (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.indicators._DamageIndicator — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.indicators._DamageIndicator._getIndicatorType (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.indicators._DamageIndicator — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.indicators._DamageIndicator.destroy (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.indicators._DamageIndicator — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.indicators._DamageIndicator.getBeginAnimationDuration (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.indicators._DamageIndicator — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.indicators._DamageIndicator.getDuration (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.indicators._DamageIndicator — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.indicators._DamageIndicator.getHitType (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.indicators._DamageIndicator — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.indicators._DamageIndicator.hideHitDirection (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.indicators._DamageIndicator — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.indicators._DamageIndicator.invalidateSettings (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.indicators._DamageIndicator — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.indicators._DamageIndicator.showHitDirection (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.indicators._DamageIndicator — INHERITS → gui.Scaleform.daapi.view.battle.shared.indicators.DamageIndicatorMeta (Runtime class __bases__)
- last_stand.gui.scaleform.daapi.view.battle.indicators._DamageIndicator — INHERITS → gui.battle_control.controllers.hit_direction_ctrl.base.IHitIndicator (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-17T13:01:46Z | runtime_introspection | Read-only REPL inventory: 29 symbols and 28 relationships.
