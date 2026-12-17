# ReloadEffect runtime API

- Module: ReloadEffect
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T13:11:42Z
- Symbols: 186
- Resources: 0

## Runtime symbols

### ReloadEffect

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 47, 
  "attribute_names": [
    "AutoReload", 
    "BARREL_DEBUG_ENABLED", 
    "BarrelReload", 
    "BigWorld", 
    "CallbackDelayer", 
    "ChargeableBurstReload", 
    "DualGunReload", 
    "ExtraShotClipReload", 
    "ExtraShotClipStates", 
    "GUN_RAMMER_EFFECT_NAME", 
    "GUN_RAMMER_TIME", 
    "IBattleSessionProvider", 
    "LOG_DEBUG", 
    "LoopSequence", 
    "ReloadEffectStrategy", 
    "ReloadEffectsType", 
    "STATIONARY_RELOAD_STATE", 
    "SimpleReload", 
    "SoundGroups", 
    "StationaryReload", 
    "TwinGunReload", 
    "_AutoReloadDesc", 
    "_BarrelReloadDesc", 
    "_CALIBER_RELOAD_SOUND_SWITCH", 
    "_ChargeableBurstReloadDesc", 
    "_DualGunReloadDesc", 
    "_ExtraShotClipReloadDesc", 
    "_GunReload", 
    "_ReloadDesc", 
    "_SimpleReloadDesc", 
    "_StationaryReloadDesc", 
    "_TwinGunReloadDesc", 
    "_createReloadEffectDesc", 
    "_logger", 
    "_needGunRammerEffect", 
    "_playGunRammerEffect", 
    "absolute_import", 
    "copy", 
    "dependency", 
    "division", 
    "effectFromSection", 
    "fabs", 
    "gEffectsDisabled", 
    "isReplayPlayingWithTimeWarp", 
    "logging", 
    "playByInstance", 
    "playByName"
  ]
}

### ReloadEffect.AutoReload

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "_AutoReload__onAlmostComplete", 
    "_AutoReload__onClipShellLoad", 
    "_AutoReload__onLoadComplete", 
    "_AutoReload__onShellInTheBarrel", 
    "onClipLoad", 
    "reloadEnd", 
    "shotFail", 
    "start", 
    "stop", 
    "updateReloadTime"
  ], 
  "bases": [
    "ReloadEffect._GunReload"
  ]
}

### ReloadEffect.AutoReload._AutoReload__onAlmostComplete

- Kind: method
- Signature: (self, time)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ReloadEffect.AutoReload", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "time"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/ReloadEffect.py", 
    "first_line": 773, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### ReloadEffect.AutoReload._AutoReload__onClipShellLoad

- Kind: method
- Signature: (self, time)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ReloadEffect.AutoReload", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "time"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/ReloadEffect.py", 
    "first_line": 764, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### ReloadEffect.AutoReload._AutoReload__onLoadComplete

- Kind: method
- Signature: (self, time)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ReloadEffect.AutoReload", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "time"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/ReloadEffect.py", 
    "first_line": 784, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### ReloadEffect.AutoReload._AutoReload__onShellInTheBarrel

- Kind: method
- Signature: (self, shellCount, reloadShellCount, time)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ReloadEffect.AutoReload", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "shellCount", 
      "reloadShellCount", 
      "time"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/ReloadEffect.py", 
    "first_line": 749, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### ReloadEffect.AutoReload.onClipLoad

- Kind: method
- Signature: (self, timeLeft, shellCount, lastShell, canBeFull)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ReloadEffect.AutoReload", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "timeLeft", 
      "shellCount", 
      "lastShell", 
      "canBeFull"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/ReloadEffect.py", 
    "first_line": 724, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### ReloadEffect.AutoReload.reloadEnd

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ReloadEffect.AutoReload", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/ReloadEffect.py", 
    "first_line": 721, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### ReloadEffect.AutoReload.shotFail

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ReloadEffect.AutoReload", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/ReloadEffect.py", 
    "first_line": 746, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### ReloadEffect.AutoReload.start

- Kind: method
- Signature: (self, shellReloadTime, alert, shellCount, reloadShellCount, shellID, reloadStart, _, __)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ReloadEffect.AutoReload", 
  "signature_details": {
    "arg_count": 9, 
    "argument_names": [
      "self", 
      "shellReloadTime", 
      "alert", 
      "shellCount", 
      "reloadShellCount", 
      "shellID", 
      "reloadStart", 
      "_", 
      "__"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/ReloadEffect.py", 
    "first_line": 675, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### ReloadEffect.AutoReload.stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ReloadEffect.AutoReload", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/ReloadEffect.py", 
    "first_line": 708, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### ReloadEffect.AutoReload.updateReloadTime

- Kind: method
- Signature: (self, timeLeft, shellCount, lastShell, canBeFull)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ReloadEffect.AutoReload", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "timeLeft", 
      "shellCount", 
      "lastShell", 
      "canBeFull"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/ReloadEffect.py", 
    "first_line": 736, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### ReloadEffect.BARREL_DEBUG_ENABLED

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.bool"
}

### ReloadEffect.BarrelReload

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "_BarrelReload__playStartLongSound", 
    "_startOneShoot", 
    "onClipLoad", 
    "reloadEnd", 
    "shotFail", 
    "start", 
    "stop", 
    "updateReloadTime"
  ], 
  "bases": [
    "ReloadEffect.SimpleReload"
  ]
}

### ReloadEffect.BarrelReload._BarrelReload__playStartLongSound

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ReloadEffect.BarrelReload", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/ReloadEffect.py", 
    "first_line": 520, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### ReloadEffect.BarrelReload._startOneShoot

- Kind: method
- Signature: (self, invokeTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ReloadEffect.BarrelReload", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "invokeTime"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/ReloadEffect.py", 
    "first_line": 512, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### ReloadEffect.BarrelReload.onClipLoad

- Kind: method
- Signature: (self, timeLeft, shellsInClip, lastShell, canBeFull)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ReloadEffect.BarrelReload", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "timeLeft", 
      "shellsInClip", 
      "lastShell", 
      "canBeFull"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/ReloadEffect.py", 
    "first_line": 503, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### ReloadEffect.BarrelReload.reloadEnd

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ReloadEffect.BarrelReload", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/ReloadEffect.py", 
    "first_line": 500, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### ReloadEffect.BarrelReload.shotFail

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ReloadEffect.BarrelReload", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/ReloadEffect.py", 
    "first_line": 509, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### ReloadEffect.BarrelReload.start

- Kind: method
- Signature: (self, shellReloadTime, alert, shellCount, reloadShellCount, shellID, reloadStart, clipCapacity, ammoStatesInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ReloadEffect.BarrelReload", 
  "signature_details": {
    "arg_count": 9, 
    "argument_names": [
      "self", 
      "shellReloadTime", 
      "alert", 
      "shellCount", 
      "reloadShellCount", 
      "shellID", 
      "reloadStart", 
      "clipCapacity", 
      "ammoStatesInfo"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/ReloadEffect.py", 
    "first_line": 451, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### ReloadEffect.BarrelReload.stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ReloadEffect.BarrelReload", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/ReloadEffect.py", 
    "first_line": 492, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### ReloadEffect.BarrelReload.updateReloadTime

- Kind: method
- Signature: (self, timeLeft, shellCount, lastShell, canBeFull)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ReloadEffect.BarrelReload", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "timeLeft", 
      "shellCount", 
      "lastShell", 
      "canBeFull"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/ReloadEffect.py", 
    "first_line": 506, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### ReloadEffect.CallbackDelayer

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

### ReloadEffect.CallbackDelayer._CallbackDelayer__funcWrapper

- Kind: method
- Signature: (self, func, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ReloadEffect.CallbackDelayer", 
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

### ReloadEffect.CallbackDelayer.clearCallbacks

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ReloadEffect.CallbackDelayer", 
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

### ReloadEffect.CallbackDelayer.delayCallback

- Kind: method
- Signature: (self, seconds, func, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ReloadEffect.CallbackDelayer", 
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

### ReloadEffect.CallbackDelayer.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ReloadEffect.CallbackDelayer", 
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

### ReloadEffect.CallbackDelayer.hasDelayedCallback

- Kind: method
- Signature: (self, func)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ReloadEffect.CallbackDelayer", 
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

### ReloadEffect.CallbackDelayer.stopCallback

- Kind: method
- Signature: (self, func)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ReloadEffect.CallbackDelayer", 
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

### ReloadEffect.ChargeableBurstReload

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
  "attribute_names": [
    "_ChargeableBurstReload__playDelayedBurstSounds", 
    "_ChargeableBurstReload__playDelayedReloadBetweenBurstSounds", 
    "_ChargeableBurstReload__playLastShellSound", 
    "_ChargeableBurstReload__playNextShellLoadedSound", 
    "_ChargeableBurstReload__playNextShellLoadingSound", 
    "_ChargeableBurstReload__playOneShellSound", 
    "_ChargeableBurstReload__stopCallbacks", 
    "_ChargeableBurstReload__updateBurstActive", 
    "_ChargeableBurstReload__updateBurstShoot", 
    "onAmmoStatesInfoUpdate", 
    "reloadEnd", 
    "start", 
    "stop"
  ], 
  "bases": [
    "ReloadEffect.SimpleReload"
  ]
}

### ReloadEffect.ChargeableBurstReload._ChargeableBurstReload__playDelayedBurstSounds

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ReloadEffect.ChargeableBurstReload", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/ReloadEffect.py", 
    "first_line": 1161, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### ReloadEffect.ChargeableBurstReload._ChargeableBurstReload__playDelayedReloadBetweenBurstSounds

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ReloadEffect.ChargeableBurstReload", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/ReloadEffect.py", 
    "first_line": 1142, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### ReloadEffect.ChargeableBurstReload._ChargeableBurstReload__playLastShellSound

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ReloadEffect.ChargeableBurstReload", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/ReloadEffect.py", 
    "first_line": 1185, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### ReloadEffect.ChargeableBurstReload._ChargeableBurstReload__playNextShellLoadedSound

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ReloadEffect.ChargeableBurstReload", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/ReloadEffect.py", 
    "first_line": 1191, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### ReloadEffect.ChargeableBurstReload._ChargeableBurstReload__playNextShellLoadingSound

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ReloadEffect.ChargeableBurstReload", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/ReloadEffect.py", 
    "first_line": 1188, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### ReloadEffect.ChargeableBurstReload._ChargeableBurstReload__playOneShellSound

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ReloadEffect.ChargeableBurstReload", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/ReloadEffect.py", 
    "first_line": 1182, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### ReloadEffect.ChargeableBurstReload._ChargeableBurstReload__stopCallbacks

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ReloadEffect.ChargeableBurstReload", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/ReloadEffect.py", 
    "first_line": 1194, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### ReloadEffect.ChargeableBurstReload._ChargeableBurstReload__updateBurstActive

- Kind: method
- Signature: (self, isActive)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ReloadEffect.ChargeableBurstReload", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "isActive"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/ReloadEffect.py", 
    "first_line": 1100, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### ReloadEffect.ChargeableBurstReload._ChargeableBurstReload__updateBurstShoot

- Kind: method
- Signature: (self, burstShots, burstCount)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ReloadEffect.ChargeableBurstReload", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "burstShots", 
      "burstCount"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/ReloadEffect.py", 
    "first_line": 1123, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### ReloadEffect.ChargeableBurstReload.onAmmoStatesInfoUpdate

- Kind: method
- Signature: (self, ammoStatesInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ReloadEffect.ChargeableBurstReload", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "ammoStatesInfo"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/ReloadEffect.py", 
    "first_line": 1094, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### ReloadEffect.ChargeableBurstReload.reloadEnd

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ReloadEffect.ChargeableBurstReload", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/ReloadEffect.py", 
    "first_line": 1090, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### ReloadEffect.ChargeableBurstReload.start

- Kind: method
- Signature: (self, shellReloadTime, alert, shellCount, reloadShellCount, shellID, reloadStart, clipCapacity, ammoStatesInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ReloadEffect.ChargeableBurstReload", 
  "signature_details": {
    "arg_count": 9, 
    "argument_names": [
      "self", 
      "shellReloadTime", 
      "alert", 
      "shellCount", 
      "reloadShellCount", 
      "shellID", 
      "reloadStart", 
      "clipCapacity", 
      "ammoStatesInfo"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/ReloadEffect.py", 
    "first_line": 1029, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### ReloadEffect.ChargeableBurstReload.stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ReloadEffect.ChargeableBurstReload", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/ReloadEffect.py", 
    "first_line": 1080, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### ReloadEffect.DualGunReload

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_DualGunReload__onAmmoLow", 
    "_DualGunReload__onReloadStart", 
    "reloadEnd", 
    "start", 
    "stop", 
    "stopSoundEffect"
  ], 
  "bases": [
    "ReloadEffect._GunReload"
  ]
}

### ReloadEffect.DualGunReload._DualGunReload__onAmmoLow

- Kind: method
- Signature: (self, time)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ReloadEffect.DualGunReload", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "time"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/ReloadEffect.py", 
    "first_line": 856, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### ReloadEffect.DualGunReload._DualGunReload__onReloadStart

- Kind: method
- Signature: (self, time)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ReloadEffect.DualGunReload", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "time"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/ReloadEffect.py", 
    "first_line": 846, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### ReloadEffect.DualGunReload.reloadEnd

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ReloadEffect.DualGunReload", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/ReloadEffect.py", 
    "first_line": 843, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### ReloadEffect.DualGunReload.start

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ReloadEffect.DualGunReload", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "shellReloadTime", 
      "ammoLow", 
      "directTrigger"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/ReloadEffect.py", 
    "first_line": 806, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### ReloadEffect.DualGunReload.stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ReloadEffect.DualGunReload", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/ReloadEffect.py", 
    "first_line": 833, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### ReloadEffect.DualGunReload.stopSoundEffect

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ReloadEffect.DualGunReload", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/ReloadEffect.py", 
    "first_line": 828, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### ReloadEffect.ExtraShotClipReload

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_ExtraShotClipReload__playStartLongSound", 
    "_ExtraShotClipReload__reloadLongSound", 
    "_ExtraShotClipReload__startOneShoot", 
    "_calculateReloadFlags", 
    "reloadEnd", 
    "start", 
    "stop"
  ], 
  "bases": [
    "ReloadEffect.SimpleReload"
  ]
}

### ReloadEffect.ExtraShotClipReload._ExtraShotClipReload__playStartLongSound

- Kind: method
- Signature: (self, isClipFull)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ReloadEffect.ExtraShotClipReload", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "isClipFull"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/ReloadEffect.py", 
    "first_line": 999, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### ReloadEffect.ExtraShotClipReload._ExtraShotClipReload__reloadLongSound

- Kind: method
- Signature: (self, alert, reloadShellCount, reloadStart, shellReloadTime, extraReloadState, isClipFull)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ReloadEffect.ExtraShotClipReload", 
  "signature_details": {
    "arg_count": 7, 
    "argument_names": [
      "self", 
      "alert", 
      "reloadShellCount", 
      "reloadStart", 
      "shellReloadTime", 
      "extraReloadState", 
      "isClipFull"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/ReloadEffect.py", 
    "first_line": 980, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### ReloadEffect.ExtraShotClipReload._ExtraShotClipReload__startOneShoot

- Kind: method
- Signature: (self, invokeTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ReloadEffect.ExtraShotClipReload", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "invokeTime"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/ReloadEffect.py", 
    "first_line": 976, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### ReloadEffect.ExtraShotClipReload._calculateReloadFlags

- Kind: method
- Signature: (cls, reloadInProgress, _, __, ___, ammoStatesInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ReloadEffect.ExtraShotClipReload", 
  "signature_details": {
    "arg_count": 6, 
    "argument_names": [
      "cls", 
      "reloadInProgress", 
      "_", 
      "__", 
      "___", 
      "ammoStatesInfo"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/ReloadEffect.py", 
    "first_line": 969, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### ReloadEffect.ExtraShotClipReload.reloadEnd

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ReloadEffect.ExtraShotClipReload", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/ReloadEffect.py", 
    "first_line": 964, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### ReloadEffect.ExtraShotClipReload.start

- Kind: method
- Signature: (self, shellReloadTime, alert, shellCount, reloadShellCount, shellID, reloadStart, clipCapacity, ammoStatesInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ReloadEffect.ExtraShotClipReload", 
  "signature_details": {
    "arg_count": 9, 
    "argument_names": [
      "self", 
      "shellReloadTime", 
      "alert", 
      "shellCount", 
      "reloadShellCount", 
      "shellID", 
      "reloadStart", 
      "clipCapacity", 
      "ammoStatesInfo"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/ReloadEffect.py", 
    "first_line": 924, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### ReloadEffect.ExtraShotClipReload.stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ReloadEffect.ExtraShotClipReload", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/ReloadEffect.py", 
    "first_line": 959, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### ReloadEffect.ExtraShotClipStates

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "EXTRA_FULL_RELOAD", 
    "FULL_RELOAD_WITH_EXTRA_TIME", 
    "NONE"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### ReloadEffect.GUN_RAMMER_EFFECT_NAME

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### ReloadEffect.GUN_RAMMER_TIME

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.float"
}

### ReloadEffect.IBattleSessionProvider

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 38, 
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

### ReloadEffect.IBattleSessionProvider.addArenaCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ReloadEffect.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "controller"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1018, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### ReloadEffect.IBattleSessionProvider.addHitDirection

- Kind: method
- Signature: (self, hitDirYaw, attackerID, damage, isBlocked, critFlags, isHighExplosive, damagedID, attackReasonID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ReloadEffect.IBattleSessionProvider", 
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
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1087, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### ReloadEffect.IBattleSessionProvider.addViewComponent

- Kind: method
- Signature: (self, componentID, component, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ReloadEffect.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "componentID", 
      "component"
    ], 
    "code_flags": 16459, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1034, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

### ReloadEffect.IBattleSessionProvider.arenaVisitor

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "ReloadEffect.IBattleSessionProvider"
}

### ReloadEffect.IBattleSessionProvider.battleCache

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "ReloadEffect.IBattleSessionProvider"
}

### ReloadEffect.IBattleSessionProvider.dynamic

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "ReloadEffect.IBattleSessionProvider"
}

### ReloadEffect.IBattleSessionProvider.exit

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ReloadEffect.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1046, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### ReloadEffect.IBattleSessionProvider.getArenaDP

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ReloadEffect.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1014, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### ReloadEffect.IBattleSessionProvider.getCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ReloadEffect.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 998, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### ReloadEffect.IBattleSessionProvider.getExitResult

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ReloadEffect.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1042, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### ReloadEffect.IBattleSessionProvider.handleContexChatCommand

- Kind: method
- Signature: (self, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ReloadEffect.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "key"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1104, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### ReloadEffect.IBattleSessionProvider.handleShortcutChatCommand

- Kind: method
- Signature: (self, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ReloadEffect.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "key"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1100, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### ReloadEffect.IBattleSessionProvider.invalidateVehicleState

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ReloadEffect.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "state", 
      "value", 
      "vehicleID"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "0"
    ], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1071, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### ReloadEffect.IBattleSessionProvider.invitations

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "ReloadEffect.IBattleSessionProvider"
}

### ReloadEffect.IBattleSessionProvider.isReplayPlaying

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "ReloadEffect.IBattleSessionProvider"
}

### ReloadEffect.IBattleSessionProvider.movingToRespawnBase

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ReloadEffect.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicle"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1067, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### ReloadEffect.IBattleSessionProvider.registerViewComponents

- Kind: method
- Signature: (self, *data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ReloadEffect.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1030, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### ReloadEffect.IBattleSessionProvider.registerViewComponentsCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ReloadEffect.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "controller"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1026, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### ReloadEffect.IBattleSessionProvider.removeArenaCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ReloadEffect.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "controller"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1022, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### ReloadEffect.IBattleSessionProvider.removeViewComponent

- Kind: method
- Signature: (self, componentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ReloadEffect.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "componentID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1038, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### ReloadEffect.IBattleSessionProvider.repairPointAction

- Kind: method
- Signature: (self, repairPointIndex, action, nextActionTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ReloadEffect.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "repairPointIndex", 
      "action", 
      "nextActionTime"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1079, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### ReloadEffect.IBattleSessionProvider.sendRequest

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ReloadEffect.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "ctx", 
      "callback", 
      "allowDelay"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1002, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### ReloadEffect.IBattleSessionProvider.setPlayerVehicle

- Kind: method
- Signature: (self, vID, vDesc)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ReloadEffect.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "vID", 
      "vDesc"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1006, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### ReloadEffect.IBattleSessionProvider.setVehicleHealth

- Kind: method
- Signature: (self, isPlayerVehicle, vehicleID, newHealth, attackerID, attackReasonID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ReloadEffect.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 6, 
    "argument_names": [
      "self", 
      "isPlayerVehicle", 
      "vehicleID", 
      "newHealth", 
      "attackerID", 
      "attackReasonID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1075, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### ReloadEffect.IBattleSessionProvider.shared

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "ReloadEffect.IBattleSessionProvider"
}

### ReloadEffect.IBattleSessionProvider.start

- Kind: method
- Signature: (self, setup)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ReloadEffect.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "setup"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1051, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### ReloadEffect.IBattleSessionProvider.startVehicleVisual

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ReloadEffect.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "vProxy", 
      "isImmediate"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1092, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### ReloadEffect.IBattleSessionProvider.stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ReloadEffect.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1055, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### ReloadEffect.IBattleSessionProvider.stopVehicleVisual

- Kind: method
- Signature: (self, vehicleID, isPlayerVehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ReloadEffect.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "vehicleID", 
      "isPlayerVehicle"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1096, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### ReloadEffect.IBattleSessionProvider.switchToPostmortem

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ReloadEffect.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "noRespawnPossible", 
      "respawnAvailable"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "True", 
      "False"
    ], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1059, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### ReloadEffect.IBattleSessionProvider.switchVehicle

- Kind: method
- Signature: (self, vehicleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ReloadEffect.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicleID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1010, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### ReloadEffect.IBattleSessionProvider.updateAvatarPrivateStats

- Kind: method
- Signature: (self, stats)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ReloadEffect.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "stats"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1083, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### ReloadEffect.IBattleSessionProvider.updateObservedVehicleData

- Kind: method
- Signature: (self, vID, extraData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ReloadEffect.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "vID", 
      "extraData"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1112, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### ReloadEffect.IBattleSessionProvider.updateVehicleEffects

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ReloadEffect.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicle"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1108, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### ReloadEffect.IBattleSessionProvider.updateVehicleQuickShellChanger

- Kind: method
- Signature: (self, isActive)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ReloadEffect.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "isActive"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1063, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### ReloadEffect.LOG_DEBUG

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 82015, 
    "defaults": [], 
    "filename": "scripts/common/debug_utils.py", 
    "first_line": 74, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### ReloadEffect.LoopSequence

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_LoopSequence__generateTimeLine", 
    "_LoopSequence__start", 
    "_LoopSequence__startCallback", 
    "isPlaying", 
    "schedule", 
    "stop"
  ], 
  "bases": [
    "helpers.CallbackDelayer.CallbackDelayer"
  ]
}

### ReloadEffect.LoopSequence._LoopSequence__generateTimeLine

- Kind: method
- Signature: (self, loopStartDT, loopDuration, count)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ReloadEffect.LoopSequence", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "loopStartDT", 
      "loopDuration", 
      "count"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/ReloadEffect.py", 
    "first_line": 624, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### ReloadEffect.LoopSequence._LoopSequence__start

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ReloadEffect.LoopSequence", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/ReloadEffect.py", 
    "first_line": 594, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### ReloadEffect.LoopSequence._LoopSequence__startCallback

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ReloadEffect.LoopSequence", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/ReloadEffect.py", 
    "first_line": 602, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### ReloadEffect.LoopSequence.isPlaying

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ReloadEffect.LoopSequence", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/ReloadEffect.py", 
    "first_line": 591, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### ReloadEffect.LoopSequence.schedule

- Kind: method
- Signature: (self, reloadD, shellCount)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ReloadEffect.LoopSequence", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "reloadD", 
      "shellCount"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/ReloadEffect.py", 
    "first_line": 553, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### ReloadEffect.LoopSequence.stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ReloadEffect.LoopSequence", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/ReloadEffect.py", 
    "first_line": 581, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### ReloadEffect.ReloadEffectStrategy

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 15, 
  "attribute_names": [
    "_ReloadEffectStrategy__currentReloadEffect", 
    "_ReloadEffectStrategy__gunReloadEffect", 
    "_ReloadEffectStrategy__intuitionReloadEffect", 
    "_ReloadEffectStrategy__reloadInProgress", 
    "_ReloadEffectStrategy__reloadStartEffect", 
    "_ReloadEffectStrategy__sessionProvider", 
    "getGunReloadType", 
    "getRelloadEffect", 
    "onAmmoStatesInfoUpdate", 
    "onClipLoad", 
    "reloadEnd", 
    "shotFail", 
    "start", 
    "stop", 
    "updateReloadTime"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### ReloadEffect.ReloadEffectStrategy._ReloadEffectStrategy__reloadStartEffect

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ReloadEffect.ReloadEffectStrategy", 
  "signature_details": {
    "arg_count": 6, 
    "argument_names": [
      "self", 
      "timeLeft", 
      "clipCapacity", 
      "reloadFromStart", 
      "ammoStatesInfo", 
      "directTrigger"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/ReloadEffect.py", 
    "first_line": 1351, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### ReloadEffect.ReloadEffectStrategy.getGunReloadType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ReloadEffect.ReloadEffectStrategy", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/ReloadEffect.py", 
    "first_line": 1336, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### ReloadEffect.ReloadEffectStrategy.getRelloadEffect

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ReloadEffect.ReloadEffectStrategy", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/ReloadEffect.py", 
    "first_line": 1342, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### ReloadEffect.ReloadEffectStrategy.onAmmoStatesInfoUpdate

- Kind: method
- Signature: (self, ammoStatesInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ReloadEffect.ReloadEffectStrategy", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "ammoStatesInfo"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/ReloadEffect.py", 
    "first_line": 1339, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### ReloadEffect.ReloadEffectStrategy.onClipLoad

- Kind: method
- Signature: (self, timeLeft, shellsInClip, lastShell, canBeFull)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ReloadEffect.ReloadEffectStrategy", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "timeLeft", 
      "shellsInClip", 
      "lastShell", 
      "canBeFull"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/ReloadEffect.py", 
    "first_line": 1319, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### ReloadEffect.ReloadEffectStrategy.reloadEnd

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ReloadEffect.ReloadEffectStrategy", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/ReloadEffect.py", 
    "first_line": 1331, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### ReloadEffect.ReloadEffectStrategy.shotFail

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ReloadEffect.ReloadEffectStrategy", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/ReloadEffect.py", 
    "first_line": 1327, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### ReloadEffect.ReloadEffectStrategy.start

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ReloadEffect.ReloadEffectStrategy", 
  "signature_details": {
    "arg_count": 6, 
    "argument_names": [
      "self", 
      "timeLeft", 
      "baseTime", 
      "clipCapacity", 
      "ammoStatesInfo", 
      "directTrigger"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/ReloadEffect.py", 
    "first_line": 1308, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### ReloadEffect.ReloadEffectStrategy.stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ReloadEffect.ReloadEffectStrategy", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/ReloadEffect.py", 
    "first_line": 1313, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### ReloadEffect.ReloadEffectStrategy.updateReloadTime

- Kind: method
- Signature: (self, timeLeft, shellCount, lastShell, canBeFull)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ReloadEffect.ReloadEffectStrategy", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "timeLeft", 
      "shellCount", 
      "lastShell", 
      "canBeFull"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/ReloadEffect.py", 
    "first_line": 1323, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### ReloadEffect.ReloadEffectsType

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "AUTO_RELOAD", 
    "BARREL_RELOAD", 
    "CHARGEABLEBURST_RELOAD", 
    "DUALGUN_RELOAD", 
    "EXTRASHOTCLIP_RELOAD", 
    "SIMPLE_RELOAD", 
    "STATIONARY_RELOAD", 
    "TWINGUN_RELOAD"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### ReloadEffect.STATIONARY_RELOAD_STATE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "FINISHING", 
    "FIXING_GUN", 
    "IDLE", 
    "PREPARING", 
    "RELOADING", 
    "TO_RELOADING_STATES", 
    "TRANSITION_STATES", 
    "toString"
  ], 
  "bases": []
}

### ReloadEffect.STATIONARY_RELOAD_STATE.toString

- Kind: method
- Signature: (cls, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ReloadEffect.STATIONARY_RELOAD_STATE", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "value"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/constants.py", 
    "first_line": 6145, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### ReloadEffect.SimpleReload

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_SimpleReload__playSound", 
    "onClipLoad", 
    "reloadEnd", 
    "shotFail", 
    "start", 
    "stop", 
    "updateReloadTime"
  ], 
  "bases": [
    "ReloadEffect._GunReload"
  ]
}

### ReloadEffect.SimpleReload._SimpleReload__playSound

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ReloadEffect.SimpleReload", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/ReloadEffect.py", 
    "first_line": 430, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### ReloadEffect.SimpleReload.onClipLoad

- Kind: method
- Signature: (self, timeLeft, shellsInClip, lastShell, canBeFull)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ReloadEffect.SimpleReload", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "timeLeft", 
      "shellsInClip", 
      "lastShell", 
      "canBeFull"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/ReloadEffect.py", 
    "first_line": 421, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### ReloadEffect.SimpleReload.reloadEnd

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ReloadEffect.SimpleReload", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/ReloadEffect.py", 
    "first_line": 418, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### ReloadEffect.SimpleReload.shotFail

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ReloadEffect.SimpleReload", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/ReloadEffect.py", 
    "first_line": 427, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### ReloadEffect.SimpleReload.start

- Kind: method
- Signature: (self, shellReloadTime, alert, shellCount, reloadShellCount, shellID, reloadStart, clipCapacity, ammoStatesInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ReloadEffect.SimpleReload", 
  "signature_details": {
    "arg_count": 9, 
    "argument_names": [
      "self", 
      "shellReloadTime", 
      "alert", 
      "shellCount", 
      "reloadShellCount", 
      "shellID", 
      "reloadStart", 
      "clipCapacity", 
      "ammoStatesInfo"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/ReloadEffect.py", 
    "first_line": 388, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### ReloadEffect.SimpleReload.stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ReloadEffect.SimpleReload", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/ReloadEffect.py", 
    "first_line": 409, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### ReloadEffect.SimpleReload.updateReloadTime

- Kind: method
- Signature: (self, timeLeft, shellCount, lastShell, canBeFull)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ReloadEffect.SimpleReload", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "timeLeft", 
      "shellCount", 
      "lastShell", 
      "canBeFull"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/ReloadEffect.py", 
    "first_line": 424, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### ReloadEffect.StationaryReload

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "_StationaryReload__playStartLongSound", 
    "_StationaryReload__sessionProvider", 
    "_calculateReloadFlags", 
    "_getStationaryReloadState", 
    "_startOneShoot", 
    "reloadEnd", 
    "start", 
    "stop"
  ], 
  "bases": [
    "ReloadEffect.SimpleReload"
  ]
}

### ReloadEffect.StationaryReload._StationaryReload__playStartLongSound

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ReloadEffect.StationaryReload", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/ReloadEffect.py", 
    "first_line": 1285, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### ReloadEffect.StationaryReload._calculateReloadFlags

- Kind: method
- Signature: (cls, reloadInProgress, timeLeft, baseTime, clipCapacity, ammoStatesInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ReloadEffect.StationaryReload", 
  "signature_details": {
    "arg_count": 6, 
    "argument_names": [
      "cls", 
      "reloadInProgress", 
      "timeLeft", 
      "baseTime", 
      "clipCapacity", 
      "ammoStatesInfo"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/ReloadEffect.py", 
    "first_line": 1272, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### ReloadEffect.StationaryReload._getStationaryReloadState

- Kind: method
- Signature: (cls, ammoStatesInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ReloadEffect.StationaryReload", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "ammoStatesInfo"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/ReloadEffect.py", 
    "first_line": 1267, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### ReloadEffect.StationaryReload._startOneShoot

- Kind: method
- Signature: (self, invokeTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ReloadEffect.StationaryReload", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "invokeTime"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/ReloadEffect.py", 
    "first_line": 1281, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### ReloadEffect.StationaryReload.reloadEnd

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ReloadEffect.StationaryReload", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/ReloadEffect.py", 
    "first_line": 1264, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### ReloadEffect.StationaryReload.start

- Kind: method
- Signature: (self, shellReloadTime, alert, shellCount, reloadShellCount, shellID, reloadStart, clipCapacity, ammoStatesInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ReloadEffect.StationaryReload", 
  "signature_details": {
    "arg_count": 9, 
    "argument_names": [
      "self", 
      "shellReloadTime", 
      "alert", 
      "shellCount", 
      "reloadShellCount", 
      "shellID", 
      "reloadStart", 
      "clipCapacity", 
      "ammoStatesInfo"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/ReloadEffect.py", 
    "first_line": 1214, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### ReloadEffect.StationaryReload.stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ReloadEffect.StationaryReload", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/ReloadEffect.py", 
    "first_line": 1259, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### ReloadEffect.TwinGunReload

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_TwinGunReload__onReloadStart", 
    "reloadEnd", 
    "start", 
    "stop"
  ], 
  "bases": [
    "ReloadEffect._GunReload"
  ]
}

### ReloadEffect.TwinGunReload._TwinGunReload__onReloadStart

- Kind: method
- Signature: (self, time)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ReloadEffect.TwinGunReload", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "time"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/ReloadEffect.py", 
    "first_line": 905, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### ReloadEffect.TwinGunReload.reloadEnd

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ReloadEffect.TwinGunReload", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/ReloadEffect.py", 
    "first_line": 902, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### ReloadEffect.TwinGunReload.start

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ReloadEffect.TwinGunReload", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "shellReloadTime", 
      "isTwinShot"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/ReloadEffect.py", 
    "first_line": 877, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### ReloadEffect.TwinGunReload.stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ReloadEffect.TwinGunReload", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/ReloadEffect.py", 
    "first_line": 896, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### ReloadEffect._AutoReloadDesc

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 15, 
  "attribute_names": [
    "almostComplete", 
    "almostCompleteT", 
    "ammoLow", 
    "autoLoaderFull", 
    "caliber", 
    "clipShellLoad", 
    "clipShellLoadT", 
    "create", 
    "createIntuitionReload", 
    "duration", 
    "effectType", 
    "lastShellAlert", 
    "reloadStart", 
    "shotFail", 
    "soundEvent"
  ], 
  "bases": [
    "ReloadEffect._ReloadDesc"
  ]
}

### ReloadEffect._AutoReloadDesc.create

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ReloadEffect._AutoReloadDesc", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/ReloadEffect.py", 
    "first_line": 221, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### ReloadEffect._AutoReloadDesc.createIntuitionReload

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ReloadEffect._AutoReloadDesc", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/ReloadEffect.py", 
    "first_line": 224, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### ReloadEffect._BarrelReloadDesc

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
  "attribute_names": [
    "ammoLow", 
    "caliber", 
    "create", 
    "createIntuitionReload", 
    "lastShellAlert", 
    "loopShell", 
    "loopShellLast", 
    "shellDt", 
    "shellDtLast", 
    "shellDuration", 
    "startLong", 
    "startLoop", 
    "stopLoop"
  ], 
  "bases": [
    "ReloadEffect._SimpleReloadDesc"
  ]
}

### ReloadEffect._BarrelReloadDesc.create

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ReloadEffect._BarrelReloadDesc", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/ReloadEffect.py", 
    "first_line": 174, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### ReloadEffect._BarrelReloadDesc.createIntuitionReload

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ReloadEffect._BarrelReloadDesc", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/ReloadEffect.py", 
    "first_line": 177, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### ReloadEffect._CALIBER_RELOAD_SOUND_SWITCH

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### ReloadEffect._ChargeableBurstReloadDesc

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "burstLastShell", 
    "burstLastShellOffset", 
    "burstOneShell", 
    "burstOneShellOffset", 
    "burstReady", 
    "create", 
    "createIntuitionReload", 
    "nextBurstShellLoaded", 
    "nextBurstShellLoadedOffset", 
    "nextBurstShellLoading", 
    "nextBurstShellLoadingOffset"
  ], 
  "bases": [
    "ReloadEffect._SimpleReloadDesc"
  ]
}

### ReloadEffect._ChargeableBurstReloadDesc.create

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ReloadEffect._ChargeableBurstReloadDesc", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/ReloadEffect.py", 
    "first_line": 276, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### ReloadEffect._ChargeableBurstReloadDesc.createIntuitionReload

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ReloadEffect._ChargeableBurstReloadDesc", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/ReloadEffect.py", 
    "first_line": 279, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### ReloadEffect._DualGunReloadDesc

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "ammoLowSound", 
    "caliber", 
    "create", 
    "createIntuitionReload", 
    "runTimeDelta", 
    "runTimeDeltaAmmoLow"
  ], 
  "bases": [
    "ReloadEffect._SimpleReloadDesc"
  ]
}

### ReloadEffect._DualGunReloadDesc.create

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ReloadEffect._DualGunReloadDesc", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/ReloadEffect.py", 
    "first_line": 117, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### ReloadEffect._DualGunReloadDesc.createIntuitionReload

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ReloadEffect._DualGunReloadDesc", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/ReloadEffect.py", 
    "first_line": 120, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### ReloadEffect._ExtraShotClipReloadDesc

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "create", 
    "extraShellCancel", 
    "extraShellDtLast", 
    "extraShellFinish", 
    "extraShellStart", 
    "extraShellStopUtility", 
    "extraShellduration"
  ], 
  "bases": [
    "ReloadEffect._BarrelReloadDesc"
  ]
}

### ReloadEffect._ExtraShotClipReloadDesc.create

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ReloadEffect._ExtraShotClipReloadDesc", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/ReloadEffect.py", 
    "first_line": 249, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### ReloadEffect._GunReload

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "_calculateReloadFlags", 
    "_checkAndPlayGunRammerEffect", 
    "_desc", 
    "_stopGunRammerEffect", 
    "calculateReloadFlags", 
    "getEffectType", 
    "onAmmoStatesInfoUpdate", 
    "stopSoundEffect"
  ], 
  "bases": [
    "helpers.CallbackDelayer.CallbackDelayer"
  ]
}

### ReloadEffect._GunReload._calculateReloadFlags

- Kind: method
- Signature: (cls, reloadInProgress, timeLeft, baseTime, _, __)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ReloadEffect._GunReload", 
  "signature_details": {
    "arg_count": 6, 
    "argument_names": [
      "cls", 
      "reloadInProgress", 
      "timeLeft", 
      "baseTime", 
      "_", 
      "__"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/ReloadEffect.py", 
    "first_line": 353, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### ReloadEffect._GunReload._checkAndPlayGunRammerEffect

- Kind: method
- Signature: (self, reloadTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ReloadEffect._GunReload", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "reloadTime"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/ReloadEffect.py", 
    "first_line": 357, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### ReloadEffect._GunReload._stopGunRammerEffect

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ReloadEffect._GunReload", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/ReloadEffect.py", 
    "first_line": 368, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### ReloadEffect._GunReload.calculateReloadFlags

- Kind: method
- Signature: (self, reloadInProgress, timeLeft, baseTime, clipCapacity, ammoStatesInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ReloadEffect._GunReload", 
  "signature_details": {
    "arg_count": 6, 
    "argument_names": [
      "self", 
      "reloadInProgress", 
      "timeLeft", 
      "baseTime", 
      "clipCapacity", 
      "ammoStatesInfo"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/ReloadEffect.py", 
    "first_line": 339, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### ReloadEffect._GunReload.getEffectType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ReloadEffect._GunReload", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/ReloadEffect.py", 
    "first_line": 330, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### ReloadEffect._GunReload.onAmmoStatesInfoUpdate

- Kind: method
- Signature: (self, ammoStatesInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ReloadEffect._GunReload", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "ammoStatesInfo"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/ReloadEffect.py", 
    "first_line": 333, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### ReloadEffect._GunReload.stopSoundEffect

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ReloadEffect._GunReload", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/ReloadEffect.py", 
    "first_line": 336, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### ReloadEffect._ReloadDesc

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_intuitionOverrides", 
    "create", 
    "createIntuitionReload", 
    "hasUniqueIntuitionReload"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### ReloadEffect._ReloadDesc.create

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ReloadEffect._ReloadDesc", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/ReloadEffect.py", 
    "first_line": 72, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### ReloadEffect._ReloadDesc.createIntuitionReload

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ReloadEffect._ReloadDesc", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/ReloadEffect.py", 
    "first_line": 75, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### ReloadEffect._ReloadDesc.hasUniqueIntuitionReload

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ReloadEffect._ReloadDesc", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/ReloadEffect.py", 
    "first_line": 78, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### ReloadEffect._SimpleReloadDesc

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "create", 
    "createIntuitionReload", 
    "duration", 
    "effectType", 
    "soundEvent"
  ], 
  "bases": [
    "ReloadEffect._ReloadDesc"
  ]
}

### ReloadEffect._SimpleReloadDesc.create

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ReloadEffect._SimpleReloadDesc", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/ReloadEffect.py", 
    "first_line": 96, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### ReloadEffect._SimpleReloadDesc.createIntuitionReload

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ReloadEffect._SimpleReloadDesc", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/ReloadEffect.py", 
    "first_line": 99, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### ReloadEffect._StationaryReloadDesc

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "create"
  ], 
  "bases": [
    "ReloadEffect._BarrelReloadDesc"
  ]
}

### ReloadEffect._StationaryReloadDesc.create

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ReloadEffect._StationaryReloadDesc", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/ReloadEffect.py", 
    "first_line": 294, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### ReloadEffect._TwinGunReloadDesc

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "caliber", 
    "create", 
    "createIntuitionReload", 
    "runTimeDeltaOneGun", 
    "runTimeDeltaTwinGun", 
    "twinGunSound"
  ], 
  "bases": [
    "ReloadEffect._SimpleReloadDesc"
  ]
}

### ReloadEffect._TwinGunReloadDesc.create

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ReloadEffect._TwinGunReloadDesc", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/ReloadEffect.py", 
    "first_line": 135, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### ReloadEffect._TwinGunReloadDesc.createIntuitionReload

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ReloadEffect._TwinGunReloadDesc", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/ReloadEffect.py", 
    "first_line": 138, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### ReloadEffect._createReloadEffectDesc

- Kind: function
- Signature: (eType, dataSection, parentSection)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "eType", 
      "dataSection", 
      "parentSection"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/ReloadEffect.py", 
    "first_line": 42, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### ReloadEffect._logger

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
      "type": "logging.RootLogger"
    }, 
    {
      "name": "level", 
      "type": "__builtin__.int"
    }
  ], 
  "class": "BWLogging.BWLogger"
}

### ReloadEffect._needGunRammerEffect

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/client/helpers/dependency.py", 
    "first_line": 148, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### ReloadEffect._playGunRammerEffect

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/ReloadEffect.py", 
    "first_line": 1403, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### ReloadEffect.copy

- Kind: function
- Signature: (x)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "x"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/copy.py", 
    "first_line": 66, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### ReloadEffect.effectFromSection

- Kind: function
- Signature: (section, parentSection)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "section", 
      "parentSection"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/ReloadEffect.py", 
    "first_line": 298, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### ReloadEffect.fabs

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

fabs(x)

Return the absolute value of the float x.

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "callable_type": "__builtin__.builtin_function_or_method", 
    "doc_signature": "fabs(x)\n\nReturn the absolute value of the float x.", 
    "kind": "native_callable"
  }
}

### ReloadEffect.gEffectsDisabled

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
    "filename": "scripts/client/helpers/__init__.py", 
    "first_line": 30, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### ReloadEffect.isReplayPlayingWithTimeWarp

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/ReloadEffect.py", 
    "first_line": 303, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### ReloadEffect.playByInstance

- Kind: function
- Signature: (soundInstance)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "soundInstance"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/ReloadEffect.py", 
    "first_line": 316, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### ReloadEffect.playByName

- Kind: function
- Signature: (soundName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "soundName"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/ReloadEffect.py", 
    "first_line": 309, 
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

- ReloadEffect.AutoReload — DECLARES_METHOD → ReloadEffect.AutoReload._AutoReload__onAlmostComplete (Runtime class dictionary)
- ReloadEffect.AutoReload — DECLARES_METHOD → ReloadEffect.AutoReload._AutoReload__onClipShellLoad (Runtime class dictionary)
- ReloadEffect.AutoReload — DECLARES_METHOD → ReloadEffect.AutoReload._AutoReload__onLoadComplete (Runtime class dictionary)
- ReloadEffect.AutoReload — DECLARES_METHOD → ReloadEffect.AutoReload._AutoReload__onShellInTheBarrel (Runtime class dictionary)
- ReloadEffect.AutoReload — DECLARES_METHOD → ReloadEffect.AutoReload.onClipLoad (Runtime class dictionary)
- ReloadEffect.AutoReload — DECLARES_METHOD → ReloadEffect.AutoReload.reloadEnd (Runtime class dictionary)
- ReloadEffect.AutoReload — DECLARES_METHOD → ReloadEffect.AutoReload.shotFail (Runtime class dictionary)
- ReloadEffect.AutoReload — DECLARES_METHOD → ReloadEffect.AutoReload.start (Runtime class dictionary)
- ReloadEffect.AutoReload — DECLARES_METHOD → ReloadEffect.AutoReload.stop (Runtime class dictionary)
- ReloadEffect.AutoReload — DECLARES_METHOD → ReloadEffect.AutoReload.updateReloadTime (Runtime class dictionary)
- ReloadEffect.AutoReload — INHERITS → ReloadEffect._GunReload (Runtime class __bases__)
- ReloadEffect.BarrelReload — DECLARES_METHOD → ReloadEffect.BarrelReload._BarrelReload__playStartLongSound (Runtime class dictionary)
- ReloadEffect.BarrelReload — DECLARES_METHOD → ReloadEffect.BarrelReload._startOneShoot (Runtime class dictionary)
- ReloadEffect.BarrelReload — DECLARES_METHOD → ReloadEffect.BarrelReload.onClipLoad (Runtime class dictionary)
- ReloadEffect.BarrelReload — DECLARES_METHOD → ReloadEffect.BarrelReload.reloadEnd (Runtime class dictionary)
- ReloadEffect.BarrelReload — DECLARES_METHOD → ReloadEffect.BarrelReload.shotFail (Runtime class dictionary)
- ReloadEffect.BarrelReload — DECLARES_METHOD → ReloadEffect.BarrelReload.start (Runtime class dictionary)
- ReloadEffect.BarrelReload — DECLARES_METHOD → ReloadEffect.BarrelReload.stop (Runtime class dictionary)
- ReloadEffect.BarrelReload — DECLARES_METHOD → ReloadEffect.BarrelReload.updateReloadTime (Runtime class dictionary)
- ReloadEffect.BarrelReload — INHERITS → ReloadEffect.SimpleReload (Runtime class __bases__)
- ReloadEffect.CallbackDelayer — DECLARES_METHOD → ReloadEffect.CallbackDelayer._CallbackDelayer__funcWrapper (Runtime class dictionary)
- ReloadEffect.CallbackDelayer — DECLARES_METHOD → ReloadEffect.CallbackDelayer.clearCallbacks (Runtime class dictionary)
- ReloadEffect.CallbackDelayer — DECLARES_METHOD → ReloadEffect.CallbackDelayer.delayCallback (Runtime class dictionary)
- ReloadEffect.CallbackDelayer — DECLARES_METHOD → ReloadEffect.CallbackDelayer.destroy (Runtime class dictionary)
- ReloadEffect.CallbackDelayer — DECLARES_METHOD → ReloadEffect.CallbackDelayer.hasDelayedCallback (Runtime class dictionary)
- ReloadEffect.CallbackDelayer — DECLARES_METHOD → ReloadEffect.CallbackDelayer.stopCallback (Runtime class dictionary)
- ReloadEffect.CallbackDelayer — INHERITS → helpers.CallbackDelayer.ICallbackDelayer (Runtime class __bases__)
- ReloadEffect.ChargeableBurstReload — DECLARES_METHOD → ReloadEffect.ChargeableBurstReload._ChargeableBurstReload__playDelayedBurstSounds (Runtime class dictionary)
- ReloadEffect.ChargeableBurstReload — DECLARES_METHOD → ReloadEffect.ChargeableBurstReload._ChargeableBurstReload__playDelayedReloadBetweenBurstSounds (Runtime class dictionary)
- ReloadEffect.ChargeableBurstReload — DECLARES_METHOD → ReloadEffect.ChargeableBurstReload._ChargeableBurstReload__playLastShellSound (Runtime class dictionary)
- ReloadEffect.ChargeableBurstReload — DECLARES_METHOD → ReloadEffect.ChargeableBurstReload._ChargeableBurstReload__playNextShellLoadedSound (Runtime class dictionary)
- ReloadEffect.ChargeableBurstReload — DECLARES_METHOD → ReloadEffect.ChargeableBurstReload._ChargeableBurstReload__playNextShellLoadingSound (Runtime class dictionary)
- ReloadEffect.ChargeableBurstReload — DECLARES_METHOD → ReloadEffect.ChargeableBurstReload._ChargeableBurstReload__playOneShellSound (Runtime class dictionary)
- ReloadEffect.ChargeableBurstReload — DECLARES_METHOD → ReloadEffect.ChargeableBurstReload._ChargeableBurstReload__stopCallbacks (Runtime class dictionary)
- ReloadEffect.ChargeableBurstReload — DECLARES_METHOD → ReloadEffect.ChargeableBurstReload._ChargeableBurstReload__updateBurstActive (Runtime class dictionary)
- ReloadEffect.ChargeableBurstReload — DECLARES_METHOD → ReloadEffect.ChargeableBurstReload._ChargeableBurstReload__updateBurstShoot (Runtime class dictionary)
- ReloadEffect.ChargeableBurstReload — DECLARES_METHOD → ReloadEffect.ChargeableBurstReload.onAmmoStatesInfoUpdate (Runtime class dictionary)
- ReloadEffect.ChargeableBurstReload — DECLARES_METHOD → ReloadEffect.ChargeableBurstReload.reloadEnd (Runtime class dictionary)
- ReloadEffect.ChargeableBurstReload — DECLARES_METHOD → ReloadEffect.ChargeableBurstReload.start (Runtime class dictionary)
- ReloadEffect.ChargeableBurstReload — DECLARES_METHOD → ReloadEffect.ChargeableBurstReload.stop (Runtime class dictionary)
- ReloadEffect.ChargeableBurstReload — INHERITS → ReloadEffect.SimpleReload (Runtime class __bases__)
- ReloadEffect.DualGunReload — DECLARES_METHOD → ReloadEffect.DualGunReload._DualGunReload__onAmmoLow (Runtime class dictionary)
- ReloadEffect.DualGunReload — DECLARES_METHOD → ReloadEffect.DualGunReload._DualGunReload__onReloadStart (Runtime class dictionary)
- ReloadEffect.DualGunReload — DECLARES_METHOD → ReloadEffect.DualGunReload.reloadEnd (Runtime class dictionary)
- ReloadEffect.DualGunReload — DECLARES_METHOD → ReloadEffect.DualGunReload.start (Runtime class dictionary)
- ReloadEffect.DualGunReload — DECLARES_METHOD → ReloadEffect.DualGunReload.stop (Runtime class dictionary)
- ReloadEffect.DualGunReload — DECLARES_METHOD → ReloadEffect.DualGunReload.stopSoundEffect (Runtime class dictionary)
- ReloadEffect.DualGunReload — INHERITS → ReloadEffect._GunReload (Runtime class __bases__)
- ReloadEffect.ExtraShotClipReload — DECLARES_METHOD → ReloadEffect.ExtraShotClipReload._ExtraShotClipReload__playStartLongSound (Runtime class dictionary)
- ReloadEffect.ExtraShotClipReload — DECLARES_METHOD → ReloadEffect.ExtraShotClipReload._ExtraShotClipReload__reloadLongSound (Runtime class dictionary)
- ReloadEffect.ExtraShotClipReload — DECLARES_METHOD → ReloadEffect.ExtraShotClipReload._ExtraShotClipReload__startOneShoot (Runtime class dictionary)
- ReloadEffect.ExtraShotClipReload — DECLARES_METHOD → ReloadEffect.ExtraShotClipReload._calculateReloadFlags (Runtime class dictionary)
- ReloadEffect.ExtraShotClipReload — DECLARES_METHOD → ReloadEffect.ExtraShotClipReload.reloadEnd (Runtime class dictionary)
- ReloadEffect.ExtraShotClipReload — DECLARES_METHOD → ReloadEffect.ExtraShotClipReload.start (Runtime class dictionary)
- ReloadEffect.ExtraShotClipReload — DECLARES_METHOD → ReloadEffect.ExtraShotClipReload.stop (Runtime class dictionary)
- ReloadEffect.ExtraShotClipReload — INHERITS → ReloadEffect.SimpleReload (Runtime class __bases__)
- ReloadEffect.ExtraShotClipStates — INHERITS → __builtin__.object (Runtime class __bases__)
- ReloadEffect.IBattleSessionProvider — DECLARES_METHOD → ReloadEffect.IBattleSessionProvider.addArenaCtrl (Runtime class dictionary)
- ReloadEffect.IBattleSessionProvider — DECLARES_METHOD → ReloadEffect.IBattleSessionProvider.addHitDirection (Runtime class dictionary)
- ReloadEffect.IBattleSessionProvider — DECLARES_METHOD → ReloadEffect.IBattleSessionProvider.addViewComponent (Runtime class dictionary)
- ReloadEffect.IBattleSessionProvider — DECLARES_METHOD → ReloadEffect.IBattleSessionProvider.exit (Runtime class dictionary)
- ReloadEffect.IBattleSessionProvider — DECLARES_METHOD → ReloadEffect.IBattleSessionProvider.getArenaDP (Runtime class dictionary)
- ReloadEffect.IBattleSessionProvider — DECLARES_METHOD → ReloadEffect.IBattleSessionProvider.getCtx (Runtime class dictionary)
- ReloadEffect.IBattleSessionProvider — DECLARES_METHOD → ReloadEffect.IBattleSessionProvider.getExitResult (Runtime class dictionary)
- ReloadEffect.IBattleSessionProvider — DECLARES_METHOD → ReloadEffect.IBattleSessionProvider.handleContexChatCommand (Runtime class dictionary)
- ReloadEffect.IBattleSessionProvider — DECLARES_METHOD → ReloadEffect.IBattleSessionProvider.handleShortcutChatCommand (Runtime class dictionary)
- ReloadEffect.IBattleSessionProvider — DECLARES_METHOD → ReloadEffect.IBattleSessionProvider.invalidateVehicleState (Runtime class dictionary)
- ReloadEffect.IBattleSessionProvider — DECLARES_METHOD → ReloadEffect.IBattleSessionProvider.movingToRespawnBase (Runtime class dictionary)
- ReloadEffect.IBattleSessionProvider — DECLARES_METHOD → ReloadEffect.IBattleSessionProvider.registerViewComponents (Runtime class dictionary)
- ReloadEffect.IBattleSessionProvider — DECLARES_METHOD → ReloadEffect.IBattleSessionProvider.registerViewComponentsCtrl (Runtime class dictionary)
- ReloadEffect.IBattleSessionProvider — DECLARES_METHOD → ReloadEffect.IBattleSessionProvider.removeArenaCtrl (Runtime class dictionary)
- ReloadEffect.IBattleSessionProvider — DECLARES_METHOD → ReloadEffect.IBattleSessionProvider.removeViewComponent (Runtime class dictionary)
- ReloadEffect.IBattleSessionProvider — DECLARES_METHOD → ReloadEffect.IBattleSessionProvider.repairPointAction (Runtime class dictionary)
- ReloadEffect.IBattleSessionProvider — DECLARES_METHOD → ReloadEffect.IBattleSessionProvider.sendRequest (Runtime class dictionary)
- ReloadEffect.IBattleSessionProvider — DECLARES_METHOD → ReloadEffect.IBattleSessionProvider.setPlayerVehicle (Runtime class dictionary)
- ReloadEffect.IBattleSessionProvider — DECLARES_METHOD → ReloadEffect.IBattleSessionProvider.setVehicleHealth (Runtime class dictionary)
- ReloadEffect.IBattleSessionProvider — DECLARES_METHOD → ReloadEffect.IBattleSessionProvider.start (Runtime class dictionary)
- ReloadEffect.IBattleSessionProvider — DECLARES_METHOD → ReloadEffect.IBattleSessionProvider.startVehicleVisual (Runtime class dictionary)
- ReloadEffect.IBattleSessionProvider — DECLARES_METHOD → ReloadEffect.IBattleSessionProvider.stop (Runtime class dictionary)
- ReloadEffect.IBattleSessionProvider — DECLARES_METHOD → ReloadEffect.IBattleSessionProvider.stopVehicleVisual (Runtime class dictionary)
- ReloadEffect.IBattleSessionProvider — DECLARES_METHOD → ReloadEffect.IBattleSessionProvider.switchToPostmortem (Runtime class dictionary)
- ReloadEffect.IBattleSessionProvider — DECLARES_METHOD → ReloadEffect.IBattleSessionProvider.switchVehicle (Runtime class dictionary)
- ReloadEffect.IBattleSessionProvider — DECLARES_METHOD → ReloadEffect.IBattleSessionProvider.updateAvatarPrivateStats (Runtime class dictionary)
- ReloadEffect.IBattleSessionProvider — DECLARES_METHOD → ReloadEffect.IBattleSessionProvider.updateObservedVehicleData (Runtime class dictionary)
- ReloadEffect.IBattleSessionProvider — DECLARES_METHOD → ReloadEffect.IBattleSessionProvider.updateVehicleEffects (Runtime class dictionary)
- ReloadEffect.IBattleSessionProvider — DECLARES_METHOD → ReloadEffect.IBattleSessionProvider.updateVehicleQuickShellChanger (Runtime class dictionary)
- ReloadEffect.IBattleSessionProvider — DECLARES_PROPERTY → ReloadEffect.IBattleSessionProvider.arenaVisitor (Runtime property descriptor)
- ReloadEffect.IBattleSessionProvider — DECLARES_PROPERTY → ReloadEffect.IBattleSessionProvider.battleCache (Runtime property descriptor)
- ReloadEffect.IBattleSessionProvider — DECLARES_PROPERTY → ReloadEffect.IBattleSessionProvider.dynamic (Runtime property descriptor)
- ReloadEffect.IBattleSessionProvider — DECLARES_PROPERTY → ReloadEffect.IBattleSessionProvider.invitations (Runtime property descriptor)
- ReloadEffect.IBattleSessionProvider — DECLARES_PROPERTY → ReloadEffect.IBattleSessionProvider.isReplayPlaying (Runtime property descriptor)
- ReloadEffect.IBattleSessionProvider — DECLARES_PROPERTY → ReloadEffect.IBattleSessionProvider.shared (Runtime property descriptor)
- ReloadEffect.IBattleSessionProvider — INHERITS → __builtin__.object (Runtime class __bases__)
- ReloadEffect.LoopSequence — DECLARES_METHOD → ReloadEffect.LoopSequence._LoopSequence__generateTimeLine (Runtime class dictionary)
- ReloadEffect.LoopSequence — DECLARES_METHOD → ReloadEffect.LoopSequence._LoopSequence__start (Runtime class dictionary)
- ReloadEffect.LoopSequence — DECLARES_METHOD → ReloadEffect.LoopSequence._LoopSequence__startCallback (Runtime class dictionary)
- ReloadEffect.LoopSequence — DECLARES_METHOD → ReloadEffect.LoopSequence.isPlaying (Runtime class dictionary)
- ReloadEffect.LoopSequence — DECLARES_METHOD → ReloadEffect.LoopSequence.schedule (Runtime class dictionary)
- ReloadEffect.LoopSequence — DECLARES_METHOD → ReloadEffect.LoopSequence.stop (Runtime class dictionary)
- ReloadEffect.LoopSequence — INHERITS → helpers.CallbackDelayer.CallbackDelayer (Runtime class __bases__)
- ReloadEffect.ReloadEffectStrategy — DECLARES_METHOD → ReloadEffect.ReloadEffectStrategy._ReloadEffectStrategy__reloadStartEffect (Runtime class dictionary)
- ReloadEffect.ReloadEffectStrategy — DECLARES_METHOD → ReloadEffect.ReloadEffectStrategy.getGunReloadType (Runtime class dictionary)
- ReloadEffect.ReloadEffectStrategy — DECLARES_METHOD → ReloadEffect.ReloadEffectStrategy.getRelloadEffect (Runtime class dictionary)
- ReloadEffect.ReloadEffectStrategy — DECLARES_METHOD → ReloadEffect.ReloadEffectStrategy.onAmmoStatesInfoUpdate (Runtime class dictionary)
- ReloadEffect.ReloadEffectStrategy — DECLARES_METHOD → ReloadEffect.ReloadEffectStrategy.onClipLoad (Runtime class dictionary)
- ReloadEffect.ReloadEffectStrategy — DECLARES_METHOD → ReloadEffect.ReloadEffectStrategy.reloadEnd (Runtime class dictionary)
- ReloadEffect.ReloadEffectStrategy — DECLARES_METHOD → ReloadEffect.ReloadEffectStrategy.shotFail (Runtime class dictionary)
- ReloadEffect.ReloadEffectStrategy — DECLARES_METHOD → ReloadEffect.ReloadEffectStrategy.start (Runtime class dictionary)
- ReloadEffect.ReloadEffectStrategy — DECLARES_METHOD → ReloadEffect.ReloadEffectStrategy.stop (Runtime class dictionary)
- ReloadEffect.ReloadEffectStrategy — DECLARES_METHOD → ReloadEffect.ReloadEffectStrategy.updateReloadTime (Runtime class dictionary)
- ReloadEffect.ReloadEffectStrategy — INHERITS → __builtin__.object (Runtime class __bases__)
- ReloadEffect.ReloadEffectsType — INHERITS → __builtin__.object (Runtime class __bases__)
- ReloadEffect.STATIONARY_RELOAD_STATE — DECLARES_METHOD → ReloadEffect.STATIONARY_RELOAD_STATE.toString (Runtime class dictionary)
- ReloadEffect.SimpleReload — DECLARES_METHOD → ReloadEffect.SimpleReload._SimpleReload__playSound (Runtime class dictionary)
- ReloadEffect.SimpleReload — DECLARES_METHOD → ReloadEffect.SimpleReload.onClipLoad (Runtime class dictionary)
- ReloadEffect.SimpleReload — DECLARES_METHOD → ReloadEffect.SimpleReload.reloadEnd (Runtime class dictionary)
- ReloadEffect.SimpleReload — DECLARES_METHOD → ReloadEffect.SimpleReload.shotFail (Runtime class dictionary)
- ReloadEffect.SimpleReload — DECLARES_METHOD → ReloadEffect.SimpleReload.start (Runtime class dictionary)
- ReloadEffect.SimpleReload — DECLARES_METHOD → ReloadEffect.SimpleReload.stop (Runtime class dictionary)
- ReloadEffect.SimpleReload — DECLARES_METHOD → ReloadEffect.SimpleReload.updateReloadTime (Runtime class dictionary)
- ReloadEffect.SimpleReload — INHERITS → ReloadEffect._GunReload (Runtime class __bases__)
- ReloadEffect.StationaryReload — DECLARES_METHOD → ReloadEffect.StationaryReload._StationaryReload__playStartLongSound (Runtime class dictionary)
- ReloadEffect.StationaryReload — DECLARES_METHOD → ReloadEffect.StationaryReload._calculateReloadFlags (Runtime class dictionary)
- ReloadEffect.StationaryReload — DECLARES_METHOD → ReloadEffect.StationaryReload._getStationaryReloadState (Runtime class dictionary)
- ReloadEffect.StationaryReload — DECLARES_METHOD → ReloadEffect.StationaryReload._startOneShoot (Runtime class dictionary)
- ReloadEffect.StationaryReload — DECLARES_METHOD → ReloadEffect.StationaryReload.reloadEnd (Runtime class dictionary)
- ReloadEffect.StationaryReload — DECLARES_METHOD → ReloadEffect.StationaryReload.start (Runtime class dictionary)
- ReloadEffect.StationaryReload — DECLARES_METHOD → ReloadEffect.StationaryReload.stop (Runtime class dictionary)
- ReloadEffect.StationaryReload — INHERITS → ReloadEffect.SimpleReload (Runtime class __bases__)
- ReloadEffect.TwinGunReload — DECLARES_METHOD → ReloadEffect.TwinGunReload._TwinGunReload__onReloadStart (Runtime class dictionary)
- ReloadEffect.TwinGunReload — DECLARES_METHOD → ReloadEffect.TwinGunReload.reloadEnd (Runtime class dictionary)
- ReloadEffect.TwinGunReload — DECLARES_METHOD → ReloadEffect.TwinGunReload.start (Runtime class dictionary)
- ReloadEffect.TwinGunReload — DECLARES_METHOD → ReloadEffect.TwinGunReload.stop (Runtime class dictionary)
- ReloadEffect.TwinGunReload — INHERITS → ReloadEffect._GunReload (Runtime class __bases__)
- ReloadEffect._AutoReloadDesc — DECLARES_METHOD → ReloadEffect._AutoReloadDesc.create (Runtime class dictionary)
- ReloadEffect._AutoReloadDesc — DECLARES_METHOD → ReloadEffect._AutoReloadDesc.createIntuitionReload (Runtime class dictionary)
- ReloadEffect._AutoReloadDesc — INHERITS → ReloadEffect._ReloadDesc (Runtime class __bases__)
- ReloadEffect._BarrelReloadDesc — DECLARES_METHOD → ReloadEffect._BarrelReloadDesc.create (Runtime class dictionary)
- ReloadEffect._BarrelReloadDesc — DECLARES_METHOD → ReloadEffect._BarrelReloadDesc.createIntuitionReload (Runtime class dictionary)
- ReloadEffect._BarrelReloadDesc — INHERITS → ReloadEffect._SimpleReloadDesc (Runtime class __bases__)
- ReloadEffect._ChargeableBurstReloadDesc — DECLARES_METHOD → ReloadEffect._ChargeableBurstReloadDesc.create (Runtime class dictionary)
- ReloadEffect._ChargeableBurstReloadDesc — DECLARES_METHOD → ReloadEffect._ChargeableBurstReloadDesc.createIntuitionReload (Runtime class dictionary)
- ReloadEffect._ChargeableBurstReloadDesc — INHERITS → ReloadEffect._SimpleReloadDesc (Runtime class __bases__)
- ReloadEffect._DualGunReloadDesc — DECLARES_METHOD → ReloadEffect._DualGunReloadDesc.create (Runtime class dictionary)
- ReloadEffect._DualGunReloadDesc — DECLARES_METHOD → ReloadEffect._DualGunReloadDesc.createIntuitionReload (Runtime class dictionary)
- ReloadEffect._DualGunReloadDesc — INHERITS → ReloadEffect._SimpleReloadDesc (Runtime class __bases__)
- ReloadEffect._ExtraShotClipReloadDesc — DECLARES_METHOD → ReloadEffect._ExtraShotClipReloadDesc.create (Runtime class dictionary)
- ReloadEffect._ExtraShotClipReloadDesc — INHERITS → ReloadEffect._BarrelReloadDesc (Runtime class __bases__)
- ReloadEffect._GunReload — DECLARES_METHOD → ReloadEffect._GunReload._calculateReloadFlags (Runtime class dictionary)
- ReloadEffect._GunReload — DECLARES_METHOD → ReloadEffect._GunReload._checkAndPlayGunRammerEffect (Runtime class dictionary)
- ReloadEffect._GunReload — DECLARES_METHOD → ReloadEffect._GunReload._stopGunRammerEffect (Runtime class dictionary)
- ReloadEffect._GunReload — DECLARES_METHOD → ReloadEffect._GunReload.calculateReloadFlags (Runtime class dictionary)
- ReloadEffect._GunReload — DECLARES_METHOD → ReloadEffect._GunReload.getEffectType (Runtime class dictionary)
- ReloadEffect._GunReload — DECLARES_METHOD → ReloadEffect._GunReload.onAmmoStatesInfoUpdate (Runtime class dictionary)
- ReloadEffect._GunReload — DECLARES_METHOD → ReloadEffect._GunReload.stopSoundEffect (Runtime class dictionary)
- ReloadEffect._GunReload — INHERITS → helpers.CallbackDelayer.CallbackDelayer (Runtime class __bases__)
- ReloadEffect._ReloadDesc — DECLARES_METHOD → ReloadEffect._ReloadDesc.create (Runtime class dictionary)
- ReloadEffect._ReloadDesc — DECLARES_METHOD → ReloadEffect._ReloadDesc.createIntuitionReload (Runtime class dictionary)
- ReloadEffect._ReloadDesc — DECLARES_METHOD → ReloadEffect._ReloadDesc.hasUniqueIntuitionReload (Runtime class dictionary)
- ReloadEffect._ReloadDesc — INHERITS → __builtin__.object (Runtime class __bases__)
- ReloadEffect._SimpleReloadDesc — DECLARES_METHOD → ReloadEffect._SimpleReloadDesc.create (Runtime class dictionary)
- ReloadEffect._SimpleReloadDesc — DECLARES_METHOD → ReloadEffect._SimpleReloadDesc.createIntuitionReload (Runtime class dictionary)
- ReloadEffect._SimpleReloadDesc — INHERITS → ReloadEffect._ReloadDesc (Runtime class __bases__)
- ReloadEffect._StationaryReloadDesc — DECLARES_METHOD → ReloadEffect._StationaryReloadDesc.create (Runtime class dictionary)
- ReloadEffect._StationaryReloadDesc — INHERITS → ReloadEffect._BarrelReloadDesc (Runtime class __bases__)
- ReloadEffect._TwinGunReloadDesc — DECLARES_METHOD → ReloadEffect._TwinGunReloadDesc.create (Runtime class dictionary)
- ReloadEffect._TwinGunReloadDesc — DECLARES_METHOD → ReloadEffect._TwinGunReloadDesc.createIntuitionReload (Runtime class dictionary)
- ReloadEffect._TwinGunReloadDesc — INHERITS → ReloadEffect._SimpleReloadDesc (Runtime class __bases__)
- ReloadEffect — EXPOSES_RUNTIME_INSTANCE → BWLogging.BWLogger (Instance found in module global namespace)
- ReloadEffect — IMPORTS → BigWorld (Runtime module namespace reference)
- ReloadEffect — IMPORTS → SoundGroups (Runtime module namespace reference)
- ReloadEffect — IMPORTS → helpers.dependency (Runtime module namespace reference)
- ReloadEffect — IMPORTS → logging (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T13:11:42Z | runtime_introspection | Read-only REPL inventory: 186 symbols and 173 relationships.
