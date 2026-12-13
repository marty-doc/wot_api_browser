# LSArenaPhasesComponent runtime API

- Module: LSArenaPhasesComponent
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:33:51Z
- Symbols: 55
- Resources: 0

## Runtime symbols

### LSArenaPhasesComponent

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 25, 
  "attribute_names": [
    "BigWorld", 
    "CallbackDelayer", 
    "DynamicScriptComponent", 
    "EVENT_BUS_SCOPE", 
    "EffectsListPlayer", 
    "Event", 
    "GameEvent", 
    "INVALID_PHASE", 
    "LSArenaPhasesComponent", 
    "LSEffects", 
    "LSEnvironmentSwitcher", 
    "_logger", 
    "absolute_import", 
    "effectsFromSection", 
    "g_eventBus", 
    "getEffectSection", 
    "isPlayerAvatar", 
    "logging", 
    "newFakeModel"
  ]
}

### LSArenaPhasesComponent.CallbackDelayer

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

### LSArenaPhasesComponent.CallbackDelayer._CallbackDelayer__funcWrapper

- Kind: method
- Signature: (self, func, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSArenaPhasesComponent.CallbackDelayer"
}

### LSArenaPhasesComponent.CallbackDelayer.clearCallbacks

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSArenaPhasesComponent.CallbackDelayer"
}

### LSArenaPhasesComponent.CallbackDelayer.delayCallback

- Kind: method
- Signature: (self, seconds, func, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSArenaPhasesComponent.CallbackDelayer"
}

### LSArenaPhasesComponent.CallbackDelayer.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSArenaPhasesComponent.CallbackDelayer"
}

### LSArenaPhasesComponent.CallbackDelayer.hasDelayedCallback

- Kind: method
- Signature: (self, func)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSArenaPhasesComponent.CallbackDelayer"
}

### LSArenaPhasesComponent.CallbackDelayer.stopCallback

- Kind: method
- Signature: (self, func)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSArenaPhasesComponent.CallbackDelayer"
}

### LSArenaPhasesComponent.DynamicScriptComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
  "attribute_names": [
    "_DynamicScriptComponent__onAvatarReady", 
    "_isAvatarReady", 
    "_isValid", 
    "_onAvatarReady", 
    "keyName", 
    "onDestroy", 
    "onLeaveWorld", 
    "spaceID"
  ], 
  "bases": [
    "BigWorld.DynamicScriptComponent"
  ]
}

### LSArenaPhasesComponent.DynamicScriptComponent._DynamicScriptComponent__onAvatarReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSArenaPhasesComponent.DynamicScriptComponent"
}

### LSArenaPhasesComponent.DynamicScriptComponent._isAvatarReady

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "LSArenaPhasesComponent.DynamicScriptComponent"
}

### LSArenaPhasesComponent.DynamicScriptComponent._isValid

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "LSArenaPhasesComponent.DynamicScriptComponent"
}

### LSArenaPhasesComponent.DynamicScriptComponent._onAvatarReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSArenaPhasesComponent.DynamicScriptComponent"
}

### LSArenaPhasesComponent.DynamicScriptComponent.keyName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "LSArenaPhasesComponent.DynamicScriptComponent"
}

### LSArenaPhasesComponent.DynamicScriptComponent.onDestroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSArenaPhasesComponent.DynamicScriptComponent"
}

### LSArenaPhasesComponent.DynamicScriptComponent.onLeaveWorld

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSArenaPhasesComponent.DynamicScriptComponent"
}

### LSArenaPhasesComponent.DynamicScriptComponent.spaceID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "LSArenaPhasesComponent.DynamicScriptComponent"
}

### LSArenaPhasesComponent.EVENT_BUS_SCOPE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "ALL", 
    "BATTLE", 
    "DEFAULT", 
    "GLOBAL", 
    "LOBBY", 
    "STATS", 
    "STRONGHOLD"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### LSArenaPhasesComponent.EffectsListPlayer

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

### LSArenaPhasesComponent.EffectsListPlayer._EffectsListPlayer__getKeyPointIdx

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSArenaPhasesComponent.EffectsListPlayer"
}

### LSArenaPhasesComponent.EffectsListPlayer._EffectsListPlayer__isNeedToPlay

- Kind: method
- Signature: (self, waitForKeyOff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSArenaPhasesComponent.EffectsListPlayer"
}

### LSArenaPhasesComponent.EffectsListPlayer._EffectsListPlayer__playKeyPoint

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSArenaPhasesComponent.EffectsListPlayer"
}

### LSArenaPhasesComponent.EffectsListPlayer.clear

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSArenaPhasesComponent.EffectsListPlayer"
}

### LSArenaPhasesComponent.EffectsListPlayer.effectsList

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "LSArenaPhasesComponent.EffectsListPlayer"
}

### LSArenaPhasesComponent.EffectsListPlayer.isPlaying

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "LSArenaPhasesComponent.EffectsListPlayer"
}

### LSArenaPhasesComponent.EffectsListPlayer.keyOff

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSArenaPhasesComponent.EffectsListPlayer"
}

### LSArenaPhasesComponent.EffectsListPlayer.play

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSArenaPhasesComponent.EffectsListPlayer"
}

### LSArenaPhasesComponent.EffectsListPlayer.reattachTo

- Kind: method
- Signature: (self, model)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSArenaPhasesComponent.EffectsListPlayer"
}

### LSArenaPhasesComponent.EffectsListPlayer.stop

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSArenaPhasesComponent.EffectsListPlayer"
}

### LSArenaPhasesComponent.GameEvent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 52, 
  "attribute_names": [
    "ARENA_BORDER_TYPE_CHANGED", 
    "BATTLE_LOADING", 
    "CALLOUT_DISPLAY_EVENT", 
    "CHANGE_AMMUNITION_SETUP", 
    "CHANGE_APP_RESOLUTION", 
    "CHARGE_RELEASED", 
    "CHOICE_CONSUMABLE", 
    "COMMANDER_HINT", 
    "CONTROL_MODE_CHANGE", 
    "CROSSHAIR_VIEW", 
    "CROSSHAIR_VISIBILITY", 
    "DESTROY_TIMERS_PANEL", 
    "EVENT_STATS", 
    "FADE_OUT_AND_IN", 
    "FULL_STATS", 
    "FULL_STATS_PERSONAL_RESERVES", 
    "FULL_STATS_QUEST_PROGRESS", 
    "GO_TO_PREBATTLE_HIGHLIGHTS", 
    "GUI_VISIBILITY", 
    "GUN_MARKER_VISIBILITY", 
    "HIDE_BTN_HINT", 
    "HIDE_CURSOR", 
    "HIDE_EXTERNAL_COMPONENTS", 
    "HIDE_LOBBY_SUB_CONTAINER_ITEMS", 
    "HIDE_VEHICLE_UPGRADE", 
    "MARKERS_2D_VISIBILITY", 
    "MINIMAP_CMD", 
    "MINIMAP_VISIBLE_CMD", 
    "NEXT_PLAYERS_PANEL_MODE", 
    "ON_BACKGROUND_ALPHA_CHANGE", 
    "ON_TARGET_VEHICLE_CHANGED", 
    "PLAYING_TIME_ON_ARENA", 
    "POINT_OF_INTEREST_ADDED", 
    "POINT_OF_INTEREST_REMOVED", 
    "PREBATTLE_INPUT_STATE_LOCKED", 
    "PRE_CHARGE", 
    "RADIAL_MENU_CMD", 
    "RESPOND_TO_CALLOUT", 
    "RETURN_FROM_PREBATTLE_HIGHLIGHTS", 
    "REVEAL_LOBBY_SUB_CONTAINER_ITEMS", 
    "ROLE_HINT_TOGGLE", 
    "SCREEN_SHOT_MADE", 
    "SHOW_BTN_HINT", 
    "SHOW_CURSOR", 
    "SHOW_EXTENDED_INFO", 
    "SHOW_EXTERNAL_COMPONENTS", 
    "SNIPER_CAMERA_TRANSITION", 
    "TOGGLE_DEBUG_PIERCING_PANEL", 
    "TOGGLE_GUI", 
    "TOGGLE_VOIP_CHANNEL_ENABLED"
  ], 
  "bases": [
    "gui.shared.events.HasCtxEvent"
  ]
}

### LSArenaPhasesComponent.INVALID_PHASE

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### LSArenaPhasesComponent.LSArenaPhasesComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 19, 
  "attribute_names": [
    "_onAvatarReady", 
    "_onBattleLoading", 
    "_setupEnvironment", 
    "cleanBCMarkers", 
    "getInstance", 
    "hideVehicleOnMinimap", 
    "isLastPhase", 
    "onCleanBCMarkersRequested", 
    "onDestroy", 
    "onHideVehicleOnMinimap", 
    "onPhaseChanged", 
    "onPhaseTimeChanged", 
    "set_activeEnvironment", 
    "set_activePhase", 
    "set_isBCMarkersCleanupEnabled", 
    "set_timeLeft"
  ], 
  "bases": [
    "script_component.DynamicScriptComponent.DynamicScriptComponent"
  ]
}

### LSArenaPhasesComponent.LSArenaPhasesComponent._onAvatarReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSArenaPhasesComponent.LSArenaPhasesComponent"
}

### LSArenaPhasesComponent.LSArenaPhasesComponent._onBattleLoading

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSArenaPhasesComponent.LSArenaPhasesComponent"
}

### LSArenaPhasesComponent.LSArenaPhasesComponent._setupEnvironment

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSArenaPhasesComponent.LSArenaPhasesComponent"
}

### LSArenaPhasesComponent.LSArenaPhasesComponent.cleanBCMarkers

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSArenaPhasesComponent.LSArenaPhasesComponent"
}

### LSArenaPhasesComponent.LSArenaPhasesComponent.getInstance

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSArenaPhasesComponent.LSArenaPhasesComponent"
}

### LSArenaPhasesComponent.LSArenaPhasesComponent.hideVehicleOnMinimap

- Kind: method
- Signature: (self, vehicleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSArenaPhasesComponent.LSArenaPhasesComponent"
}

### LSArenaPhasesComponent.LSArenaPhasesComponent.isLastPhase

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSArenaPhasesComponent.LSArenaPhasesComponent"
}

### LSArenaPhasesComponent.LSArenaPhasesComponent.onDestroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSArenaPhasesComponent.LSArenaPhasesComponent"
}

### LSArenaPhasesComponent.LSArenaPhasesComponent.set_activeEnvironment

- Kind: method
- Signature: (self, prev)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSArenaPhasesComponent.LSArenaPhasesComponent"
}

### LSArenaPhasesComponent.LSArenaPhasesComponent.set_activePhase

- Kind: method
- Signature: (self, prev)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSArenaPhasesComponent.LSArenaPhasesComponent"
}

### LSArenaPhasesComponent.LSArenaPhasesComponent.set_isBCMarkersCleanupEnabled

- Kind: method
- Signature: (self, prev)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSArenaPhasesComponent.LSArenaPhasesComponent"
}

### LSArenaPhasesComponent.LSArenaPhasesComponent.set_timeLeft

- Kind: method
- Signature: (self, prev)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSArenaPhasesComponent.LSArenaPhasesComponent"
}

### LSArenaPhasesComponent.LSEffects

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "ALL", 
    "PHASE_SWITCH"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### LSArenaPhasesComponent.LSEnvironmentSwitcher

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "_cancelOngoingSwitcher", 
    "_switchEnvironment", 
    "onDestroy", 
    "setupEnvironment"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### LSArenaPhasesComponent.LSEnvironmentSwitcher._cancelOngoingSwitcher

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSArenaPhasesComponent.LSEnvironmentSwitcher"
}

### LSArenaPhasesComponent.LSEnvironmentSwitcher._switchEnvironment

- Kind: method
- Signature: (self, envName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSArenaPhasesComponent.LSEnvironmentSwitcher"
}

### LSArenaPhasesComponent.LSEnvironmentSwitcher.onDestroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSArenaPhasesComponent.LSEnvironmentSwitcher"
}

### LSArenaPhasesComponent.LSEnvironmentSwitcher.setupEnvironment

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSArenaPhasesComponent.LSEnvironmentSwitcher"
}

### LSArenaPhasesComponent._logger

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

### LSArenaPhasesComponent.effectsFromSection

- Kind: function
- Signature: (section)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### LSArenaPhasesComponent.getEffectSection

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### LSArenaPhasesComponent.isPlayerAvatar

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### LSArenaPhasesComponent.newFakeModel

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

- LSArenaPhasesComponent.CallbackDelayer — DECLARES_METHOD → LSArenaPhasesComponent.CallbackDelayer._CallbackDelayer__funcWrapper (Runtime class dictionary)
- LSArenaPhasesComponent.CallbackDelayer — DECLARES_METHOD → LSArenaPhasesComponent.CallbackDelayer.clearCallbacks (Runtime class dictionary)
- LSArenaPhasesComponent.CallbackDelayer — DECLARES_METHOD → LSArenaPhasesComponent.CallbackDelayer.delayCallback (Runtime class dictionary)
- LSArenaPhasesComponent.CallbackDelayer — DECLARES_METHOD → LSArenaPhasesComponent.CallbackDelayer.destroy (Runtime class dictionary)
- LSArenaPhasesComponent.CallbackDelayer — DECLARES_METHOD → LSArenaPhasesComponent.CallbackDelayer.hasDelayedCallback (Runtime class dictionary)
- LSArenaPhasesComponent.CallbackDelayer — DECLARES_METHOD → LSArenaPhasesComponent.CallbackDelayer.stopCallback (Runtime class dictionary)
- LSArenaPhasesComponent.CallbackDelayer — INHERITS → helpers.CallbackDelayer.ICallbackDelayer (Runtime class __bases__)
- LSArenaPhasesComponent.DynamicScriptComponent — DECLARES_METHOD → LSArenaPhasesComponent.DynamicScriptComponent._DynamicScriptComponent__onAvatarReady (Runtime class dictionary)
- LSArenaPhasesComponent.DynamicScriptComponent — DECLARES_METHOD → LSArenaPhasesComponent.DynamicScriptComponent._onAvatarReady (Runtime class dictionary)
- LSArenaPhasesComponent.DynamicScriptComponent — DECLARES_METHOD → LSArenaPhasesComponent.DynamicScriptComponent.onDestroy (Runtime class dictionary)
- LSArenaPhasesComponent.DynamicScriptComponent — DECLARES_METHOD → LSArenaPhasesComponent.DynamicScriptComponent.onLeaveWorld (Runtime class dictionary)
- LSArenaPhasesComponent.DynamicScriptComponent — DECLARES_PROPERTY → LSArenaPhasesComponent.DynamicScriptComponent._isAvatarReady (Runtime property descriptor)
- LSArenaPhasesComponent.DynamicScriptComponent — DECLARES_PROPERTY → LSArenaPhasesComponent.DynamicScriptComponent._isValid (Runtime property descriptor)
- LSArenaPhasesComponent.DynamicScriptComponent — DECLARES_PROPERTY → LSArenaPhasesComponent.DynamicScriptComponent.keyName (Runtime property descriptor)
- LSArenaPhasesComponent.DynamicScriptComponent — DECLARES_PROPERTY → LSArenaPhasesComponent.DynamicScriptComponent.spaceID (Runtime property descriptor)
- LSArenaPhasesComponent.DynamicScriptComponent — INHERITS → BigWorld.DynamicScriptComponent (Runtime class __bases__)
- LSArenaPhasesComponent.EVENT_BUS_SCOPE — INHERITS → __builtin__.object (Runtime class __bases__)
- LSArenaPhasesComponent.EffectsListPlayer — DECLARES_METHOD → LSArenaPhasesComponent.EffectsListPlayer._EffectsListPlayer__getKeyPointIdx (Runtime class dictionary)
- LSArenaPhasesComponent.EffectsListPlayer — DECLARES_METHOD → LSArenaPhasesComponent.EffectsListPlayer._EffectsListPlayer__isNeedToPlay (Runtime class dictionary)
- LSArenaPhasesComponent.EffectsListPlayer — DECLARES_METHOD → LSArenaPhasesComponent.EffectsListPlayer._EffectsListPlayer__playKeyPoint (Runtime class dictionary)
- LSArenaPhasesComponent.EffectsListPlayer — DECLARES_METHOD → LSArenaPhasesComponent.EffectsListPlayer.clear (Runtime class dictionary)
- LSArenaPhasesComponent.EffectsListPlayer — DECLARES_METHOD → LSArenaPhasesComponent.EffectsListPlayer.keyOff (Runtime class dictionary)
- LSArenaPhasesComponent.EffectsListPlayer — DECLARES_METHOD → LSArenaPhasesComponent.EffectsListPlayer.play (Runtime class dictionary)
- LSArenaPhasesComponent.EffectsListPlayer — DECLARES_METHOD → LSArenaPhasesComponent.EffectsListPlayer.reattachTo (Runtime class dictionary)
- LSArenaPhasesComponent.EffectsListPlayer — DECLARES_METHOD → LSArenaPhasesComponent.EffectsListPlayer.stop (Runtime class dictionary)
- LSArenaPhasesComponent.EffectsListPlayer — DECLARES_PROPERTY → LSArenaPhasesComponent.EffectsListPlayer.effectsList (Runtime property descriptor)
- LSArenaPhasesComponent.EffectsListPlayer — DECLARES_PROPERTY → LSArenaPhasesComponent.EffectsListPlayer.isPlaying (Runtime property descriptor)
- LSArenaPhasesComponent.EffectsListPlayer — INHERITS → __builtin__.object (Runtime class __bases__)
- LSArenaPhasesComponent.GameEvent — INHERITS → gui.shared.events.HasCtxEvent (Runtime class __bases__)
- LSArenaPhasesComponent.LSArenaPhasesComponent — DECLARES_METHOD → LSArenaPhasesComponent.LSArenaPhasesComponent._onAvatarReady (Runtime class dictionary)
- LSArenaPhasesComponent.LSArenaPhasesComponent — DECLARES_METHOD → LSArenaPhasesComponent.LSArenaPhasesComponent._onBattleLoading (Runtime class dictionary)
- LSArenaPhasesComponent.LSArenaPhasesComponent — DECLARES_METHOD → LSArenaPhasesComponent.LSArenaPhasesComponent._setupEnvironment (Runtime class dictionary)
- LSArenaPhasesComponent.LSArenaPhasesComponent — DECLARES_METHOD → LSArenaPhasesComponent.LSArenaPhasesComponent.cleanBCMarkers (Runtime class dictionary)
- LSArenaPhasesComponent.LSArenaPhasesComponent — DECLARES_METHOD → LSArenaPhasesComponent.LSArenaPhasesComponent.getInstance (Runtime class dictionary)
- LSArenaPhasesComponent.LSArenaPhasesComponent — DECLARES_METHOD → LSArenaPhasesComponent.LSArenaPhasesComponent.hideVehicleOnMinimap (Runtime class dictionary)
- LSArenaPhasesComponent.LSArenaPhasesComponent — DECLARES_METHOD → LSArenaPhasesComponent.LSArenaPhasesComponent.isLastPhase (Runtime class dictionary)
- LSArenaPhasesComponent.LSArenaPhasesComponent — DECLARES_METHOD → LSArenaPhasesComponent.LSArenaPhasesComponent.onDestroy (Runtime class dictionary)
- LSArenaPhasesComponent.LSArenaPhasesComponent — DECLARES_METHOD → LSArenaPhasesComponent.LSArenaPhasesComponent.set_activeEnvironment (Runtime class dictionary)
- LSArenaPhasesComponent.LSArenaPhasesComponent — DECLARES_METHOD → LSArenaPhasesComponent.LSArenaPhasesComponent.set_activePhase (Runtime class dictionary)
- LSArenaPhasesComponent.LSArenaPhasesComponent — DECLARES_METHOD → LSArenaPhasesComponent.LSArenaPhasesComponent.set_isBCMarkersCleanupEnabled (Runtime class dictionary)
- LSArenaPhasesComponent.LSArenaPhasesComponent — DECLARES_METHOD → LSArenaPhasesComponent.LSArenaPhasesComponent.set_timeLeft (Runtime class dictionary)
- LSArenaPhasesComponent.LSArenaPhasesComponent — INHERITS → script_component.DynamicScriptComponent.DynamicScriptComponent (Runtime class __bases__)
- LSArenaPhasesComponent.LSEffects — INHERITS → __builtin__.object (Runtime class __bases__)
- LSArenaPhasesComponent.LSEnvironmentSwitcher — DECLARES_METHOD → LSArenaPhasesComponent.LSEnvironmentSwitcher._cancelOngoingSwitcher (Runtime class dictionary)
- LSArenaPhasesComponent.LSEnvironmentSwitcher — DECLARES_METHOD → LSArenaPhasesComponent.LSEnvironmentSwitcher._switchEnvironment (Runtime class dictionary)
- LSArenaPhasesComponent.LSEnvironmentSwitcher — DECLARES_METHOD → LSArenaPhasesComponent.LSEnvironmentSwitcher.onDestroy (Runtime class dictionary)
- LSArenaPhasesComponent.LSEnvironmentSwitcher — DECLARES_METHOD → LSArenaPhasesComponent.LSEnvironmentSwitcher.setupEnvironment (Runtime class dictionary)
- LSArenaPhasesComponent.LSEnvironmentSwitcher — INHERITS → __builtin__.object (Runtime class __bases__)
- LSArenaPhasesComponent — EXPOSES_RUNTIME_INSTANCE → BWLogging.BWLogger (Instance found in module global namespace)
- LSArenaPhasesComponent — IMPORTS → BigWorld (Runtime module namespace reference)
- LSArenaPhasesComponent — IMPORTS → Event (Runtime module namespace reference)
- LSArenaPhasesComponent — IMPORTS → logging (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:33:51Z | runtime_introspection | Read-only REPL inventory: 55 symbols and 52 relationships.
