# gui.Scaleform.daapi.view.battle.shared.legacy_mechanics.dualgun_sounds runtime API

- Module: gui.Scaleform.daapi.view.battle.shared.legacy_mechanics.dualgun_sounds
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:29:02Z
- Symbols: 26
- Resources: 0

## Runtime symbols

### gui.Scaleform.daapi.view.battle.shared.legacy_mechanics.dualgun_sounds

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "BigWorld", 
    "CANT_SHOOT_ERROR", 
    "CallbackDelayer", 
    "ChargeSoundRTPCInterpolator", 
    "DualGunSoundEvents", 
    "DualGunSounds", 
    "WWISE", 
    "absolute_import", 
    "math_utils"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.legacy_mechanics.dualgun_sounds.CANT_SHOOT_ERROR

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "CHARGE_SHOT_BLOCKING", 
    "EMPTY_AUTO_CLIP", 
    "EMPTY_CLIP", 
    "GUN_OVERHEATED", 
    "LOW_CHARGE_SHOT_BLOCKING", 
    "NO_AMMO", 
    "RELOADING", 
    "UNDEFINED", 
    "WAITING"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.legacy_mechanics.dualgun_sounds.CallbackDelayer

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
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

### gui.Scaleform.daapi.view.battle.shared.legacy_mechanics.dualgun_sounds.CallbackDelayer._CallbackDelayer__funcWrapper

- Kind: method
- Signature: (self, func, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.legacy_mechanics.dualgun_sounds.CallbackDelayer", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "func"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "scripts/client/helpers/CallbackDelayer.py", 
    "first_line": 81, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.Scaleform.daapi.view.battle.shared.legacy_mechanics.dualgun_sounds.CallbackDelayer.clearCallbacks

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.legacy_mechanics.dualgun_sounds.CallbackDelayer", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/CallbackDelayer.py", 
    "first_line": 71, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.legacy_mechanics.dualgun_sounds.CallbackDelayer.delayCallback

- Kind: method
- Signature: (self, seconds, func, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.legacy_mechanics.dualgun_sounds.CallbackDelayer", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "seconds", 
      "func"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "scripts/client/helpers/CallbackDelayer.py", 
    "first_line": 96, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.Scaleform.daapi.view.battle.shared.legacy_mechanics.dualgun_sounds.CallbackDelayer.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.legacy_mechanics.dualgun_sounds.CallbackDelayer", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/CallbackDelayer.py", 
    "first_line": 66, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.legacy_mechanics.dualgun_sounds.CallbackDelayer.hasDelayedCallback

- Kind: method
- Signature: (self, func)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.legacy_mechanics.dualgun_sounds.CallbackDelayer", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "func"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/CallbackDelayer.py", 
    "first_line": 115, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.legacy_mechanics.dualgun_sounds.CallbackDelayer.stopCallback

- Kind: method
- Signature: (self, func)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.legacy_mechanics.dualgun_sounds.CallbackDelayer", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "func"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/CallbackDelayer.py", 
    "first_line": 107, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.legacy_mechanics.dualgun_sounds.ChargeSoundRTPCInterpolator

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "_ChargeSoundRTPCInterpolator__update", 
    "disable", 
    "enable"
  ], 
  "bases": [
    "helpers.CallbackDelayer.CallbackDelayer"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.legacy_mechanics.dualgun_sounds.ChargeSoundRTPCInterpolator._ChargeSoundRTPCInterpolator__update

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.legacy_mechanics.dualgun_sounds.ChargeSoundRTPCInterpolator", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/legacy_mechanics/dualgun_sounds.py", 
    "first_line": 51, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.legacy_mechanics.dualgun_sounds.ChargeSoundRTPCInterpolator.disable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.legacy_mechanics.dualgun_sounds.ChargeSoundRTPCInterpolator", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/legacy_mechanics/dualgun_sounds.py", 
    "first_line": 44, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.legacy_mechanics.dualgun_sounds.ChargeSoundRTPCInterpolator.enable

- Kind: method
- Signature: (self, interpolationTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.legacy_mechanics.dualgun_sounds.ChargeSoundRTPCInterpolator", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "interpolationTime"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/legacy_mechanics/dualgun_sounds.py", 
    "first_line": 38, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.legacy_mechanics.dualgun_sounds.DualGunSoundEvents

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
  "attribute_names": [
    "CHARGE_CANCEL", 
    "CHARGE_FAILED", 
    "CHARGE_FX", 
    "CHARGE_PRE", 
    "CHARGE_PROGRESS_STOP", 
    "CHARGE_SOUND_FX_LENGTH", 
    "CHARGE_STARTED", 
    "COOLDOWN_END", 
    "DAULGUN_RELOAD_SNIPER_SWITCH", 
    "NOT_ENOUGH_SHELLS", 
    "RTPC_CHARGE_PROGRESS", 
    "WEAPON_CHANGED", 
    "WEAPON_CHANGED_SOUND_LENGTH"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.legacy_mechanics.dualgun_sounds.DualGunSounds

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "_DualGunSounds__runChangeWeaponSound", 
    "_DualGunSounds__runCooldownEndSound", 
    "_DualGunSounds__runFXSound", 
    "onChargeCanceled", 
    "onChargeReleased", 
    "onChargeStarted", 
    "onComponentDisposed", 
    "onCooldownEnd", 
    "onObserverSwitched", 
    "onPreChargeStarted", 
    "onWeaponChanged"
  ], 
  "bases": [
    "helpers.CallbackDelayer.CallbackDelayer"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.legacy_mechanics.dualgun_sounds.DualGunSounds._DualGunSounds__runChangeWeaponSound

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.legacy_mechanics.dualgun_sounds.DualGunSounds", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/legacy_mechanics/dualgun_sounds.py", 
    "first_line": 126, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.legacy_mechanics.dualgun_sounds.DualGunSounds._DualGunSounds__runCooldownEndSound

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.legacy_mechanics.dualgun_sounds.DualGunSounds", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/legacy_mechanics/dualgun_sounds.py", 
    "first_line": 122, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.legacy_mechanics.dualgun_sounds.DualGunSounds._DualGunSounds__runFXSound

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.legacy_mechanics.dualgun_sounds.DualGunSounds", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/legacy_mechanics/dualgun_sounds.py", 
    "first_line": 118, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.legacy_mechanics.dualgun_sounds.DualGunSounds.onChargeCanceled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.legacy_mechanics.dualgun_sounds.DualGunSounds", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/legacy_mechanics/dualgun_sounds.py", 
    "first_line": 85, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.legacy_mechanics.dualgun_sounds.DualGunSounds.onChargeReleased

- Kind: method
- Signature: (canShoot, error, canMakeDualShoot)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.legacy_mechanics.dualgun_sounds.DualGunSounds", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "canShoot", 
      "error", 
      "canMakeDualShoot"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/legacy_mechanics/dualgun_sounds.py", 
    "first_line": 110, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.legacy_mechanics.dualgun_sounds.DualGunSounds.onChargeStarted

- Kind: method
- Signature: (self, timeLeft)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.legacy_mechanics.dualgun_sounds.DualGunSounds", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "timeLeft"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/legacy_mechanics/dualgun_sounds.py", 
    "first_line": 76, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.legacy_mechanics.dualgun_sounds.DualGunSounds.onComponentDisposed

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.legacy_mechanics.dualgun_sounds.DualGunSounds", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/legacy_mechanics/dualgun_sounds.py", 
    "first_line": 73, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.legacy_mechanics.dualgun_sounds.DualGunSounds.onCooldownEnd

- Kind: method
- Signature: (self, leftTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.legacy_mechanics.dualgun_sounds.DualGunSounds", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "leftTime"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/legacy_mechanics/dualgun_sounds.py", 
    "first_line": 98, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.legacy_mechanics.dualgun_sounds.DualGunSounds.onObserverSwitched

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.legacy_mechanics.dualgun_sounds.DualGunSounds", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/legacy_mechanics/dualgun_sounds.py", 
    "first_line": 103, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.legacy_mechanics.dualgun_sounds.DualGunSounds.onPreChargeStarted

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.legacy_mechanics.dualgun_sounds.DualGunSounds", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/legacy_mechanics/dualgun_sounds.py", 
    "first_line": 106, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.legacy_mechanics.dualgun_sounds.DualGunSounds.onWeaponChanged

- Kind: method
- Signature: (self, leftTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.legacy_mechanics.dualgun_sounds.DualGunSounds", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "leftTime"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/legacy_mechanics/dualgun_sounds.py", 
    "first_line": 92, 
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

- gui.Scaleform.daapi.view.battle.shared.legacy_mechanics.dualgun_sounds.CANT_SHOOT_ERROR — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.legacy_mechanics.dualgun_sounds.CallbackDelayer — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.legacy_mechanics.dualgun_sounds.CallbackDelayer._CallbackDelayer__funcWrapper (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.legacy_mechanics.dualgun_sounds.CallbackDelayer — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.legacy_mechanics.dualgun_sounds.CallbackDelayer.clearCallbacks (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.legacy_mechanics.dualgun_sounds.CallbackDelayer — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.legacy_mechanics.dualgun_sounds.CallbackDelayer.delayCallback (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.legacy_mechanics.dualgun_sounds.CallbackDelayer — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.legacy_mechanics.dualgun_sounds.CallbackDelayer.destroy (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.legacy_mechanics.dualgun_sounds.CallbackDelayer — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.legacy_mechanics.dualgun_sounds.CallbackDelayer.hasDelayedCallback (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.legacy_mechanics.dualgun_sounds.CallbackDelayer — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.legacy_mechanics.dualgun_sounds.CallbackDelayer.stopCallback (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.legacy_mechanics.dualgun_sounds.CallbackDelayer — INHERITS → helpers.CallbackDelayer.ICallbackDelayer (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.legacy_mechanics.dualgun_sounds.ChargeSoundRTPCInterpolator — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.legacy_mechanics.dualgun_sounds.ChargeSoundRTPCInterpolator._ChargeSoundRTPCInterpolator__update (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.legacy_mechanics.dualgun_sounds.ChargeSoundRTPCInterpolator — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.legacy_mechanics.dualgun_sounds.ChargeSoundRTPCInterpolator.disable (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.legacy_mechanics.dualgun_sounds.ChargeSoundRTPCInterpolator — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.legacy_mechanics.dualgun_sounds.ChargeSoundRTPCInterpolator.enable (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.legacy_mechanics.dualgun_sounds.ChargeSoundRTPCInterpolator — INHERITS → helpers.CallbackDelayer.CallbackDelayer (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.legacy_mechanics.dualgun_sounds.DualGunSoundEvents — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.legacy_mechanics.dualgun_sounds.DualGunSounds — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.legacy_mechanics.dualgun_sounds.DualGunSounds._DualGunSounds__runChangeWeaponSound (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.legacy_mechanics.dualgun_sounds.DualGunSounds — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.legacy_mechanics.dualgun_sounds.DualGunSounds._DualGunSounds__runCooldownEndSound (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.legacy_mechanics.dualgun_sounds.DualGunSounds — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.legacy_mechanics.dualgun_sounds.DualGunSounds._DualGunSounds__runFXSound (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.legacy_mechanics.dualgun_sounds.DualGunSounds — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.legacy_mechanics.dualgun_sounds.DualGunSounds.onChargeCanceled (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.legacy_mechanics.dualgun_sounds.DualGunSounds — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.legacy_mechanics.dualgun_sounds.DualGunSounds.onChargeReleased (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.legacy_mechanics.dualgun_sounds.DualGunSounds — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.legacy_mechanics.dualgun_sounds.DualGunSounds.onChargeStarted (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.legacy_mechanics.dualgun_sounds.DualGunSounds — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.legacy_mechanics.dualgun_sounds.DualGunSounds.onComponentDisposed (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.legacy_mechanics.dualgun_sounds.DualGunSounds — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.legacy_mechanics.dualgun_sounds.DualGunSounds.onCooldownEnd (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.legacy_mechanics.dualgun_sounds.DualGunSounds — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.legacy_mechanics.dualgun_sounds.DualGunSounds.onObserverSwitched (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.legacy_mechanics.dualgun_sounds.DualGunSounds — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.legacy_mechanics.dualgun_sounds.DualGunSounds.onPreChargeStarted (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.legacy_mechanics.dualgun_sounds.DualGunSounds — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.legacy_mechanics.dualgun_sounds.DualGunSounds.onWeaponChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.legacy_mechanics.dualgun_sounds.DualGunSounds — INHERITS → helpers.CallbackDelayer.CallbackDelayer (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.legacy_mechanics.dualgun_sounds — IMPORTS → BigWorld (Runtime module namespace reference)
- gui.Scaleform.daapi.view.battle.shared.legacy_mechanics.dualgun_sounds — IMPORTS → WWISE (Runtime module namespace reference)
- gui.Scaleform.daapi.view.battle.shared.legacy_mechanics.dualgun_sounds — IMPORTS → math_utils (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:29:02Z | runtime_introspection | Read-only REPL inventory: 26 symbols and 28 relationships.
