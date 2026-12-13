# LSBuffEffectsListPlayerComponent runtime API

- Module: LSBuffEffectsListPlayerComponent
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:33:52Z
- Symbols: 51
- Resources: 0

## Runtime symbols

### LSBuffEffectsListPlayerComponent

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 19, 
  "attribute_names": [
    "CallbackDelayer", 
    "EffectsListPlayer", 
    "LSBuffEffectComponentCommon", 
    "LSBuffEffectsListPlayerComponent", 
    "ListParam", 
    "ObjParam", 
    "ResMgr", 
    "StrParam", 
    "_START_EFFECTS_DELAY", 
    "absolute_import", 
    "effectsFromSection", 
    "groupComponent", 
    "partial"
  ]
}

### LSBuffEffectsListPlayerComponent.CallbackDelayer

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

### LSBuffEffectsListPlayerComponent.CallbackDelayer._CallbackDelayer__funcWrapper

- Kind: method
- Signature: (self, func, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSBuffEffectsListPlayerComponent.CallbackDelayer"
}

### LSBuffEffectsListPlayerComponent.CallbackDelayer.clearCallbacks

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSBuffEffectsListPlayerComponent.CallbackDelayer"
}

### LSBuffEffectsListPlayerComponent.CallbackDelayer.delayCallback

- Kind: method
- Signature: (self, seconds, func, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSBuffEffectsListPlayerComponent.CallbackDelayer"
}

### LSBuffEffectsListPlayerComponent.CallbackDelayer.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSBuffEffectsListPlayerComponent.CallbackDelayer"
}

### LSBuffEffectsListPlayerComponent.CallbackDelayer.hasDelayedCallback

- Kind: method
- Signature: (self, func)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSBuffEffectsListPlayerComponent.CallbackDelayer"
}

### LSBuffEffectsListPlayerComponent.CallbackDelayer.stopCallback

- Kind: method
- Signature: (self, func)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSBuffEffectsListPlayerComponent.CallbackDelayer"
}

### LSBuffEffectsListPlayerComponent.EffectsListPlayer

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 17, 
  "attribute_names": [
    "_EffectsListPlayer__getKeyPointIdx", 
    "_EffectsListPlayer__isNeedToPlay", 
    "_EffectsListPlayer__playKeyPoint", 
    "activeEffects", 
    "clear", 
    "clearInProgress", 
    "effectsList", 
    "isPlaying", 
    "keyOff", 
    "play", 
    "reattachTo", 
    "stop"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### LSBuffEffectsListPlayerComponent.EffectsListPlayer._EffectsListPlayer__getKeyPointIdx

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSBuffEffectsListPlayerComponent.EffectsListPlayer"
}

### LSBuffEffectsListPlayerComponent.EffectsListPlayer._EffectsListPlayer__isNeedToPlay

- Kind: method
- Signature: (self, waitForKeyOff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSBuffEffectsListPlayerComponent.EffectsListPlayer"
}

### LSBuffEffectsListPlayerComponent.EffectsListPlayer._EffectsListPlayer__playKeyPoint

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSBuffEffectsListPlayerComponent.EffectsListPlayer"
}

### LSBuffEffectsListPlayerComponent.EffectsListPlayer.clear

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSBuffEffectsListPlayerComponent.EffectsListPlayer"
}

### LSBuffEffectsListPlayerComponent.EffectsListPlayer.effectsList

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "LSBuffEffectsListPlayerComponent.EffectsListPlayer"
}

### LSBuffEffectsListPlayerComponent.EffectsListPlayer.isPlaying

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "LSBuffEffectsListPlayerComponent.EffectsListPlayer"
}

### LSBuffEffectsListPlayerComponent.EffectsListPlayer.keyOff

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSBuffEffectsListPlayerComponent.EffectsListPlayer"
}

### LSBuffEffectsListPlayerComponent.EffectsListPlayer.play

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSBuffEffectsListPlayerComponent.EffectsListPlayer"
}

### LSBuffEffectsListPlayerComponent.EffectsListPlayer.reattachTo

- Kind: method
- Signature: (self, model)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSBuffEffectsListPlayerComponent.EffectsListPlayer"
}

### LSBuffEffectsListPlayerComponent.EffectsListPlayer.stop

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSBuffEffectsListPlayerComponent.EffectsListPlayer"
}

### LSBuffEffectsListPlayerComponent.LSBuffEffectComponentCommon

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 19, 
  "attribute_names": [
    "_LSBuffEffectComponentCommon__checkSniperModeAvailable", 
    "_LSBuffEffectComponentCommon__onCameraChanged", 
    "_SNIPER_MODES", 
    "_activateEffects", 
    "_componentConfigs", 
    "_deactivateEffects", 
    "_isActive", 
    "_isInSniperMode", 
    "_isVehicleObservedByAvatar", 
    "_isVisible", 
    "_needsListenToSniperMode", 
    "_onAvatarReady", 
    "_onAvatarVehicleChanged", 
    "_onSniperModeChanged", 
    "_updateEffectsStatus", 
    "onDestroy"
  ], 
  "bases": [
    "script_component.DynamicScriptComponent.DynamicScriptComponent"
  ]
}

### LSBuffEffectsListPlayerComponent.LSBuffEffectComponentCommon._LSBuffEffectComponentCommon__checkSniperModeAvailable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSBuffEffectsListPlayerComponent.LSBuffEffectComponentCommon"
}

### LSBuffEffectsListPlayerComponent.LSBuffEffectComponentCommon._LSBuffEffectComponentCommon__onCameraChanged

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSBuffEffectsListPlayerComponent.LSBuffEffectComponentCommon"
}

### LSBuffEffectsListPlayerComponent.LSBuffEffectComponentCommon._activateEffects

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSBuffEffectsListPlayerComponent.LSBuffEffectComponentCommon"
}

### LSBuffEffectsListPlayerComponent.LSBuffEffectComponentCommon._componentConfigs

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "LSBuffEffectsListPlayerComponent.LSBuffEffectComponentCommon"
}

### LSBuffEffectsListPlayerComponent.LSBuffEffectComponentCommon._deactivateEffects

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSBuffEffectsListPlayerComponent.LSBuffEffectComponentCommon"
}

### LSBuffEffectsListPlayerComponent.LSBuffEffectComponentCommon._isActive

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "LSBuffEffectsListPlayerComponent.LSBuffEffectComponentCommon"
}

### LSBuffEffectsListPlayerComponent.LSBuffEffectComponentCommon._isInSniperMode

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "LSBuffEffectsListPlayerComponent.LSBuffEffectComponentCommon"
}

### LSBuffEffectsListPlayerComponent.LSBuffEffectComponentCommon._isVehicleObservedByAvatar

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSBuffEffectsListPlayerComponent.LSBuffEffectComponentCommon"
}

### LSBuffEffectsListPlayerComponent.LSBuffEffectComponentCommon._isVisible

- Kind: method
- Signature: (self, param)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSBuffEffectsListPlayerComponent.LSBuffEffectComponentCommon"
}

### LSBuffEffectsListPlayerComponent.LSBuffEffectComponentCommon._needsListenToSniperMode

- Kind: method
- Signature: (self, visibleTo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSBuffEffectsListPlayerComponent.LSBuffEffectComponentCommon"
}

### LSBuffEffectsListPlayerComponent.LSBuffEffectComponentCommon._onAvatarReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSBuffEffectsListPlayerComponent.LSBuffEffectComponentCommon"
}

### LSBuffEffectsListPlayerComponent.LSBuffEffectComponentCommon._onAvatarVehicleChanged

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSBuffEffectsListPlayerComponent.LSBuffEffectComponentCommon"
}

### LSBuffEffectsListPlayerComponent.LSBuffEffectComponentCommon._onSniperModeChanged

- Kind: method
- Signature: (self, isEnabled)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSBuffEffectsListPlayerComponent.LSBuffEffectComponentCommon"
}

### LSBuffEffectsListPlayerComponent.LSBuffEffectComponentCommon._updateEffectsStatus

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSBuffEffectsListPlayerComponent.LSBuffEffectComponentCommon"
}

### LSBuffEffectsListPlayerComponent.LSBuffEffectComponentCommon.onDestroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSBuffEffectsListPlayerComponent.LSBuffEffectComponentCommon"
}

### LSBuffEffectsListPlayerComponent.LSBuffEffectsListPlayerComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "_LSBuffEffectsListPlayerComponent__activateEffectsDelayed", 
    "_activateEffects", 
    "_componentConfigs", 
    "_deactivateEffects", 
    "_onSniperModeChanged", 
    "groupComponentConfig", 
    "groupComponentReader", 
    "onDestroy"
  ], 
  "bases": [
    "last_stand.ls_buff_effect_component_common.LSBuffEffectComponentCommon"
  ]
}

### LSBuffEffectsListPlayerComponent.LSBuffEffectsListPlayerComponent._LSBuffEffectsListPlayerComponent__activateEffectsDelayed

- Kind: method
- Signature: (self, effectsToStart)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSBuffEffectsListPlayerComponent.LSBuffEffectsListPlayerComponent"
}

### LSBuffEffectsListPlayerComponent.LSBuffEffectsListPlayerComponent._activateEffects

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSBuffEffectsListPlayerComponent.LSBuffEffectsListPlayerComponent"
}

### LSBuffEffectsListPlayerComponent.LSBuffEffectsListPlayerComponent._componentConfigs

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "LSBuffEffectsListPlayerComponent.LSBuffEffectsListPlayerComponent"
}

### LSBuffEffectsListPlayerComponent.LSBuffEffectsListPlayerComponent._deactivateEffects

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSBuffEffectsListPlayerComponent.LSBuffEffectsListPlayerComponent"
}

### LSBuffEffectsListPlayerComponent.LSBuffEffectsListPlayerComponent._onSniperModeChanged

- Kind: method
- Signature: (self, isEnabled)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSBuffEffectsListPlayerComponent.LSBuffEffectsListPlayerComponent"
}

### LSBuffEffectsListPlayerComponent.LSBuffEffectsListPlayerComponent.onDestroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSBuffEffectsListPlayerComponent.LSBuffEffectsListPlayerComponent"
}

### LSBuffEffectsListPlayerComponent.ListParam

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_DEFAULT", 
    "_read"
  ], 
  "bases": [
    "xml_config_specs.SimpleParam"
  ]
}

### LSBuffEffectsListPlayerComponent.ListParam._read

- Kind: method
- Signature: (self, section, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSBuffEffectsListPlayerComponent.ListParam"
}

### LSBuffEffectsListPlayerComponent.ObjParam

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "Obj", 
    "_DEFAULT", 
    "_read"
  ], 
  "bases": [
    "xml_config_specs.SimpleParam"
  ]
}

### LSBuffEffectsListPlayerComponent.ObjParam._read

- Kind: method
- Signature: (self, section, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSBuffEffectsListPlayerComponent.ObjParam"
}

### LSBuffEffectsListPlayerComponent.StrParam

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_DEFAULT", 
    "_SIMPLE_METHOD"
  ], 
  "bases": [
    "xml_config_specs.SimpleParam"
  ]
}

### LSBuffEffectsListPlayerComponent._START_EFFECTS_DELAY

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.float"
}

### LSBuffEffectsListPlayerComponent.effectsFromSection

- Kind: function
- Signature: (section)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### LSBuffEffectsListPlayerComponent.groupComponent

- Kind: function
- Signature: (**specs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### LSBuffEffectsListPlayerComponent.partial

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

partial(func, *args, **keywords) - new function with partial application
    of the given arguments and keywords.


Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "args", 
    "func", 
    "keywords"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- LSBuffEffectsListPlayerComponent.CallbackDelayer — DECLARES_METHOD → LSBuffEffectsListPlayerComponent.CallbackDelayer._CallbackDelayer__funcWrapper (Runtime class dictionary)
- LSBuffEffectsListPlayerComponent.CallbackDelayer — DECLARES_METHOD → LSBuffEffectsListPlayerComponent.CallbackDelayer.clearCallbacks (Runtime class dictionary)
- LSBuffEffectsListPlayerComponent.CallbackDelayer — DECLARES_METHOD → LSBuffEffectsListPlayerComponent.CallbackDelayer.delayCallback (Runtime class dictionary)
- LSBuffEffectsListPlayerComponent.CallbackDelayer — DECLARES_METHOD → LSBuffEffectsListPlayerComponent.CallbackDelayer.destroy (Runtime class dictionary)
- LSBuffEffectsListPlayerComponent.CallbackDelayer — DECLARES_METHOD → LSBuffEffectsListPlayerComponent.CallbackDelayer.hasDelayedCallback (Runtime class dictionary)
- LSBuffEffectsListPlayerComponent.CallbackDelayer — DECLARES_METHOD → LSBuffEffectsListPlayerComponent.CallbackDelayer.stopCallback (Runtime class dictionary)
- LSBuffEffectsListPlayerComponent.CallbackDelayer — INHERITS → helpers.CallbackDelayer.ICallbackDelayer (Runtime class __bases__)
- LSBuffEffectsListPlayerComponent.EffectsListPlayer — DECLARES_METHOD → LSBuffEffectsListPlayerComponent.EffectsListPlayer._EffectsListPlayer__getKeyPointIdx (Runtime class dictionary)
- LSBuffEffectsListPlayerComponent.EffectsListPlayer — DECLARES_METHOD → LSBuffEffectsListPlayerComponent.EffectsListPlayer._EffectsListPlayer__isNeedToPlay (Runtime class dictionary)
- LSBuffEffectsListPlayerComponent.EffectsListPlayer — DECLARES_METHOD → LSBuffEffectsListPlayerComponent.EffectsListPlayer._EffectsListPlayer__playKeyPoint (Runtime class dictionary)
- LSBuffEffectsListPlayerComponent.EffectsListPlayer — DECLARES_METHOD → LSBuffEffectsListPlayerComponent.EffectsListPlayer.clear (Runtime class dictionary)
- LSBuffEffectsListPlayerComponent.EffectsListPlayer — DECLARES_METHOD → LSBuffEffectsListPlayerComponent.EffectsListPlayer.keyOff (Runtime class dictionary)
- LSBuffEffectsListPlayerComponent.EffectsListPlayer — DECLARES_METHOD → LSBuffEffectsListPlayerComponent.EffectsListPlayer.play (Runtime class dictionary)
- LSBuffEffectsListPlayerComponent.EffectsListPlayer — DECLARES_METHOD → LSBuffEffectsListPlayerComponent.EffectsListPlayer.reattachTo (Runtime class dictionary)
- LSBuffEffectsListPlayerComponent.EffectsListPlayer — DECLARES_METHOD → LSBuffEffectsListPlayerComponent.EffectsListPlayer.stop (Runtime class dictionary)
- LSBuffEffectsListPlayerComponent.EffectsListPlayer — DECLARES_PROPERTY → LSBuffEffectsListPlayerComponent.EffectsListPlayer.effectsList (Runtime property descriptor)
- LSBuffEffectsListPlayerComponent.EffectsListPlayer — DECLARES_PROPERTY → LSBuffEffectsListPlayerComponent.EffectsListPlayer.isPlaying (Runtime property descriptor)
- LSBuffEffectsListPlayerComponent.EffectsListPlayer — INHERITS → __builtin__.object (Runtime class __bases__)
- LSBuffEffectsListPlayerComponent.LSBuffEffectComponentCommon — DECLARES_METHOD → LSBuffEffectsListPlayerComponent.LSBuffEffectComponentCommon._LSBuffEffectComponentCommon__checkSniperModeAvailable (Runtime class dictionary)
- LSBuffEffectsListPlayerComponent.LSBuffEffectComponentCommon — DECLARES_METHOD → LSBuffEffectsListPlayerComponent.LSBuffEffectComponentCommon._LSBuffEffectComponentCommon__onCameraChanged (Runtime class dictionary)
- LSBuffEffectsListPlayerComponent.LSBuffEffectComponentCommon — DECLARES_METHOD → LSBuffEffectsListPlayerComponent.LSBuffEffectComponentCommon._activateEffects (Runtime class dictionary)
- LSBuffEffectsListPlayerComponent.LSBuffEffectComponentCommon — DECLARES_METHOD → LSBuffEffectsListPlayerComponent.LSBuffEffectComponentCommon._deactivateEffects (Runtime class dictionary)
- LSBuffEffectsListPlayerComponent.LSBuffEffectComponentCommon — DECLARES_METHOD → LSBuffEffectsListPlayerComponent.LSBuffEffectComponentCommon._isVehicleObservedByAvatar (Runtime class dictionary)
- LSBuffEffectsListPlayerComponent.LSBuffEffectComponentCommon — DECLARES_METHOD → LSBuffEffectsListPlayerComponent.LSBuffEffectComponentCommon._isVisible (Runtime class dictionary)
- LSBuffEffectsListPlayerComponent.LSBuffEffectComponentCommon — DECLARES_METHOD → LSBuffEffectsListPlayerComponent.LSBuffEffectComponentCommon._needsListenToSniperMode (Runtime class dictionary)
- LSBuffEffectsListPlayerComponent.LSBuffEffectComponentCommon — DECLARES_METHOD → LSBuffEffectsListPlayerComponent.LSBuffEffectComponentCommon._onAvatarReady (Runtime class dictionary)
- LSBuffEffectsListPlayerComponent.LSBuffEffectComponentCommon — DECLARES_METHOD → LSBuffEffectsListPlayerComponent.LSBuffEffectComponentCommon._onAvatarVehicleChanged (Runtime class dictionary)
- LSBuffEffectsListPlayerComponent.LSBuffEffectComponentCommon — DECLARES_METHOD → LSBuffEffectsListPlayerComponent.LSBuffEffectComponentCommon._onSniperModeChanged (Runtime class dictionary)
- LSBuffEffectsListPlayerComponent.LSBuffEffectComponentCommon — DECLARES_METHOD → LSBuffEffectsListPlayerComponent.LSBuffEffectComponentCommon._updateEffectsStatus (Runtime class dictionary)
- LSBuffEffectsListPlayerComponent.LSBuffEffectComponentCommon — DECLARES_METHOD → LSBuffEffectsListPlayerComponent.LSBuffEffectComponentCommon.onDestroy (Runtime class dictionary)
- LSBuffEffectsListPlayerComponent.LSBuffEffectComponentCommon — DECLARES_PROPERTY → LSBuffEffectsListPlayerComponent.LSBuffEffectComponentCommon._componentConfigs (Runtime property descriptor)
- LSBuffEffectsListPlayerComponent.LSBuffEffectComponentCommon — DECLARES_PROPERTY → LSBuffEffectsListPlayerComponent.LSBuffEffectComponentCommon._isActive (Runtime property descriptor)
- LSBuffEffectsListPlayerComponent.LSBuffEffectComponentCommon — DECLARES_PROPERTY → LSBuffEffectsListPlayerComponent.LSBuffEffectComponentCommon._isInSniperMode (Runtime property descriptor)
- LSBuffEffectsListPlayerComponent.LSBuffEffectComponentCommon — INHERITS → script_component.DynamicScriptComponent.DynamicScriptComponent (Runtime class __bases__)
- LSBuffEffectsListPlayerComponent.LSBuffEffectsListPlayerComponent — DECLARES_METHOD → LSBuffEffectsListPlayerComponent.LSBuffEffectsListPlayerComponent._LSBuffEffectsListPlayerComponent__activateEffectsDelayed (Runtime class dictionary)
- LSBuffEffectsListPlayerComponent.LSBuffEffectsListPlayerComponent — DECLARES_METHOD → LSBuffEffectsListPlayerComponent.LSBuffEffectsListPlayerComponent._activateEffects (Runtime class dictionary)
- LSBuffEffectsListPlayerComponent.LSBuffEffectsListPlayerComponent — DECLARES_METHOD → LSBuffEffectsListPlayerComponent.LSBuffEffectsListPlayerComponent._deactivateEffects (Runtime class dictionary)
- LSBuffEffectsListPlayerComponent.LSBuffEffectsListPlayerComponent — DECLARES_METHOD → LSBuffEffectsListPlayerComponent.LSBuffEffectsListPlayerComponent._onSniperModeChanged (Runtime class dictionary)
- LSBuffEffectsListPlayerComponent.LSBuffEffectsListPlayerComponent — DECLARES_METHOD → LSBuffEffectsListPlayerComponent.LSBuffEffectsListPlayerComponent.onDestroy (Runtime class dictionary)
- LSBuffEffectsListPlayerComponent.LSBuffEffectsListPlayerComponent — DECLARES_PROPERTY → LSBuffEffectsListPlayerComponent.LSBuffEffectsListPlayerComponent._componentConfigs (Runtime property descriptor)
- LSBuffEffectsListPlayerComponent.LSBuffEffectsListPlayerComponent — INHERITS → last_stand.ls_buff_effect_component_common.LSBuffEffectComponentCommon (Runtime class __bases__)
- LSBuffEffectsListPlayerComponent.ListParam — DECLARES_METHOD → LSBuffEffectsListPlayerComponent.ListParam._read (Runtime class dictionary)
- LSBuffEffectsListPlayerComponent.ListParam — INHERITS → xml_config_specs.SimpleParam (Runtime class __bases__)
- LSBuffEffectsListPlayerComponent.ObjParam — DECLARES_METHOD → LSBuffEffectsListPlayerComponent.ObjParam._read (Runtime class dictionary)
- LSBuffEffectsListPlayerComponent.ObjParam — INHERITS → xml_config_specs.SimpleParam (Runtime class __bases__)
- LSBuffEffectsListPlayerComponent.StrParam — INHERITS → xml_config_specs.SimpleParam (Runtime class __bases__)
- LSBuffEffectsListPlayerComponent.partial — INHERITS → __builtin__.object (Runtime class __bases__)
- LSBuffEffectsListPlayerComponent — IMPORTS → ResMgr (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:33:52Z | runtime_introspection | Read-only REPL inventory: 51 symbols and 48 relationships.
