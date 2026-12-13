# last_stand.gui.scaleform.daapi.view.battle.postmortem_panel runtime API

- Module: last_stand.gui.scaleform.daapi.view.battle.postmortem_panel
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:33:30Z
- Symbols: 40
- Resources: 0

## Runtime symbols

### last_stand.gui.scaleform.daapi.view.battle.postmortem_panel

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 16, 
  "attribute_names": [
    "CallbackDelayer", 
    "LSArenaPhasesComponent", 
    "LSPostmortemPanel", 
    "PostmortemPanelMeta", 
    "R", 
    "_ATTACK_REASON_MSG_TO_EVENT", 
    "absolute_import", 
    "avatar_getter", 
    "backport", 
    "getVehicleRole"
  ]
}

### last_stand.gui.scaleform.daapi.view.battle.postmortem_panel.CallbackDelayer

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

### last_stand.gui.scaleform.daapi.view.battle.postmortem_panel.CallbackDelayer._CallbackDelayer__funcWrapper

- Kind: method
- Signature: (self, func, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.postmortem_panel.CallbackDelayer"
}

### last_stand.gui.scaleform.daapi.view.battle.postmortem_panel.CallbackDelayer.clearCallbacks

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.postmortem_panel.CallbackDelayer"
}

### last_stand.gui.scaleform.daapi.view.battle.postmortem_panel.CallbackDelayer.delayCallback

- Kind: method
- Signature: (self, seconds, func, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.postmortem_panel.CallbackDelayer"
}

### last_stand.gui.scaleform.daapi.view.battle.postmortem_panel.CallbackDelayer.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.postmortem_panel.CallbackDelayer"
}

### last_stand.gui.scaleform.daapi.view.battle.postmortem_panel.CallbackDelayer.hasDelayedCallback

- Kind: method
- Signature: (self, func)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.postmortem_panel.CallbackDelayer"
}

### last_stand.gui.scaleform.daapi.view.battle.postmortem_panel.CallbackDelayer.stopCallback

- Kind: method
- Signature: (self, func)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.postmortem_panel.CallbackDelayer"
}

### last_stand.gui.scaleform.daapi.view.battle.postmortem_panel.LSArenaPhasesComponent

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

### last_stand.gui.scaleform.daapi.view.battle.postmortem_panel.LSArenaPhasesComponent._onAvatarReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.postmortem_panel.LSArenaPhasesComponent"
}

### last_stand.gui.scaleform.daapi.view.battle.postmortem_panel.LSArenaPhasesComponent._onBattleLoading

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.postmortem_panel.LSArenaPhasesComponent"
}

### last_stand.gui.scaleform.daapi.view.battle.postmortem_panel.LSArenaPhasesComponent._setupEnvironment

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.postmortem_panel.LSArenaPhasesComponent"
}

### last_stand.gui.scaleform.daapi.view.battle.postmortem_panel.LSArenaPhasesComponent.cleanBCMarkers

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.postmortem_panel.LSArenaPhasesComponent"
}

### last_stand.gui.scaleform.daapi.view.battle.postmortem_panel.LSArenaPhasesComponent.getInstance

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.postmortem_panel.LSArenaPhasesComponent"
}

### last_stand.gui.scaleform.daapi.view.battle.postmortem_panel.LSArenaPhasesComponent.hideVehicleOnMinimap

- Kind: method
- Signature: (self, vehicleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.postmortem_panel.LSArenaPhasesComponent"
}

### last_stand.gui.scaleform.daapi.view.battle.postmortem_panel.LSArenaPhasesComponent.isLastPhase

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.postmortem_panel.LSArenaPhasesComponent"
}

### last_stand.gui.scaleform.daapi.view.battle.postmortem_panel.LSArenaPhasesComponent.onDestroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.postmortem_panel.LSArenaPhasesComponent"
}

### last_stand.gui.scaleform.daapi.view.battle.postmortem_panel.LSArenaPhasesComponent.set_activeEnvironment

- Kind: method
- Signature: (self, prev)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.postmortem_panel.LSArenaPhasesComponent"
}

### last_stand.gui.scaleform.daapi.view.battle.postmortem_panel.LSArenaPhasesComponent.set_activePhase

- Kind: method
- Signature: (self, prev)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.postmortem_panel.LSArenaPhasesComponent"
}

### last_stand.gui.scaleform.daapi.view.battle.postmortem_panel.LSArenaPhasesComponent.set_isBCMarkersCleanupEnabled

- Kind: method
- Signature: (self, prev)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.postmortem_panel.LSArenaPhasesComponent"
}

### last_stand.gui.scaleform.daapi.view.battle.postmortem_panel.LSArenaPhasesComponent.set_timeLeft

- Kind: method
- Signature: (self, prev)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.postmortem_panel.LSArenaPhasesComponent"
}

### last_stand.gui.scaleform.daapi.view.battle.postmortem_panel.LSPostmortemPanel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 19, 
  "attribute_names": [
    "RESPAWN_INFO", 
    "RESPAWN_TITLE", 
    "TICK_RATE", 
    "_LSPostmortemPanel__canRespawn", 
    "_LSPostmortemPanel__hasAliveTeammate", 
    "_callbacks", 
    "_dispose", 
    "_isLastPhase", 
    "_isRespawnEnabledOnServer", 
    "_makeKillerVO", 
    "_prepareMessage", 
    "_setDeadReasonInfo", 
    "_showOwnDeathInfo", 
    "_showPlayerInfo", 
    "_updateDeathInfo"
  ], 
  "bases": [
    "last_stand.gui.scaleform.daapi.view.meta.PostmortemPanelMeta.PostmortemPanelMeta"
  ]
}

### last_stand.gui.scaleform.daapi.view.battle.postmortem_panel.LSPostmortemPanel._LSPostmortemPanel__canRespawn

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.postmortem_panel.LSPostmortemPanel"
}

### last_stand.gui.scaleform.daapi.view.battle.postmortem_panel.LSPostmortemPanel._LSPostmortemPanel__hasAliveTeammate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.postmortem_panel.LSPostmortemPanel"
}

### last_stand.gui.scaleform.daapi.view.battle.postmortem_panel.LSPostmortemPanel._dispose

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.postmortem_panel.LSPostmortemPanel"
}

### last_stand.gui.scaleform.daapi.view.battle.postmortem_panel.LSPostmortemPanel._isLastPhase

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.postmortem_panel.LSPostmortemPanel"
}

### last_stand.gui.scaleform.daapi.view.battle.postmortem_panel.LSPostmortemPanel._isRespawnEnabledOnServer

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.postmortem_panel.LSPostmortemPanel"
}

### last_stand.gui.scaleform.daapi.view.battle.postmortem_panel.LSPostmortemPanel._makeKillerVO

- Kind: method
- Signature: (self, vInfoVO)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.postmortem_panel.LSPostmortemPanel"
}

### last_stand.gui.scaleform.daapi.view.battle.postmortem_panel.LSPostmortemPanel._prepareMessage

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.postmortem_panel.LSPostmortemPanel"
}

### last_stand.gui.scaleform.daapi.view.battle.postmortem_panel.LSPostmortemPanel._setDeadReasonInfo

- Kind: method
- Signature: (self, vInfoVO, reason, showVehicle, vehLvl, vehImg, vehClass, vehName, killerUserVO)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.postmortem_panel.LSPostmortemPanel"
}

### last_stand.gui.scaleform.daapi.view.battle.postmortem_panel.LSPostmortemPanel._showOwnDeathInfo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.postmortem_panel.LSPostmortemPanel"
}

### last_stand.gui.scaleform.daapi.view.battle.postmortem_panel.LSPostmortemPanel._showPlayerInfo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.postmortem_panel.LSPostmortemPanel"
}

### last_stand.gui.scaleform.daapi.view.battle.postmortem_panel.LSPostmortemPanel._updateDeathInfo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.postmortem_panel.LSPostmortemPanel"
}

### last_stand.gui.scaleform.daapi.view.battle.postmortem_panel.PostmortemPanelMeta

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "as_setCanExitS", 
    "as_setHintDescrS", 
    "as_setHintTitleS", 
    "as_showRespawnIconS", 
    "as_showSpectatorPanelS"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.postmortem_panel.PostmortemPanel"
  ]
}

### last_stand.gui.scaleform.daapi.view.battle.postmortem_panel.PostmortemPanelMeta.as_setCanExitS

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.postmortem_panel.PostmortemPanelMeta"
}

### last_stand.gui.scaleform.daapi.view.battle.postmortem_panel.PostmortemPanelMeta.as_setHintDescrS

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.postmortem_panel.PostmortemPanelMeta"
}

### last_stand.gui.scaleform.daapi.view.battle.postmortem_panel.PostmortemPanelMeta.as_setHintTitleS

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.postmortem_panel.PostmortemPanelMeta"
}

### last_stand.gui.scaleform.daapi.view.battle.postmortem_panel.PostmortemPanelMeta.as_showRespawnIconS

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.postmortem_panel.PostmortemPanelMeta"
}

### last_stand.gui.scaleform.daapi.view.battle.postmortem_panel.PostmortemPanelMeta.as_showSpectatorPanelS

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.postmortem_panel.PostmortemPanelMeta"
}

### last_stand.gui.scaleform.daapi.view.battle.postmortem_panel.getVehicleRole

- Kind: function
- Signature: (vehicleType)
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

- last_stand.gui.scaleform.daapi.view.battle.postmortem_panel.CallbackDelayer — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.postmortem_panel.CallbackDelayer._CallbackDelayer__funcWrapper (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.postmortem_panel.CallbackDelayer — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.postmortem_panel.CallbackDelayer.clearCallbacks (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.postmortem_panel.CallbackDelayer — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.postmortem_panel.CallbackDelayer.delayCallback (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.postmortem_panel.CallbackDelayer — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.postmortem_panel.CallbackDelayer.destroy (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.postmortem_panel.CallbackDelayer — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.postmortem_panel.CallbackDelayer.hasDelayedCallback (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.postmortem_panel.CallbackDelayer — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.postmortem_panel.CallbackDelayer.stopCallback (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.postmortem_panel.CallbackDelayer — INHERITS → helpers.CallbackDelayer.ICallbackDelayer (Runtime class __bases__)
- last_stand.gui.scaleform.daapi.view.battle.postmortem_panel.LSArenaPhasesComponent — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.postmortem_panel.LSArenaPhasesComponent._onAvatarReady (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.postmortem_panel.LSArenaPhasesComponent — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.postmortem_panel.LSArenaPhasesComponent._onBattleLoading (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.postmortem_panel.LSArenaPhasesComponent — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.postmortem_panel.LSArenaPhasesComponent._setupEnvironment (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.postmortem_panel.LSArenaPhasesComponent — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.postmortem_panel.LSArenaPhasesComponent.cleanBCMarkers (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.postmortem_panel.LSArenaPhasesComponent — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.postmortem_panel.LSArenaPhasesComponent.getInstance (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.postmortem_panel.LSArenaPhasesComponent — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.postmortem_panel.LSArenaPhasesComponent.hideVehicleOnMinimap (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.postmortem_panel.LSArenaPhasesComponent — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.postmortem_panel.LSArenaPhasesComponent.isLastPhase (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.postmortem_panel.LSArenaPhasesComponent — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.postmortem_panel.LSArenaPhasesComponent.onDestroy (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.postmortem_panel.LSArenaPhasesComponent — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.postmortem_panel.LSArenaPhasesComponent.set_activeEnvironment (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.postmortem_panel.LSArenaPhasesComponent — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.postmortem_panel.LSArenaPhasesComponent.set_activePhase (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.postmortem_panel.LSArenaPhasesComponent — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.postmortem_panel.LSArenaPhasesComponent.set_isBCMarkersCleanupEnabled (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.postmortem_panel.LSArenaPhasesComponent — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.postmortem_panel.LSArenaPhasesComponent.set_timeLeft (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.postmortem_panel.LSArenaPhasesComponent — INHERITS → script_component.DynamicScriptComponent.DynamicScriptComponent (Runtime class __bases__)
- last_stand.gui.scaleform.daapi.view.battle.postmortem_panel.LSPostmortemPanel — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.postmortem_panel.LSPostmortemPanel._LSPostmortemPanel__canRespawn (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.postmortem_panel.LSPostmortemPanel — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.postmortem_panel.LSPostmortemPanel._LSPostmortemPanel__hasAliveTeammate (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.postmortem_panel.LSPostmortemPanel — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.postmortem_panel.LSPostmortemPanel._dispose (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.postmortem_panel.LSPostmortemPanel — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.postmortem_panel.LSPostmortemPanel._makeKillerVO (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.postmortem_panel.LSPostmortemPanel — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.postmortem_panel.LSPostmortemPanel._prepareMessage (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.postmortem_panel.LSPostmortemPanel — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.postmortem_panel.LSPostmortemPanel._setDeadReasonInfo (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.postmortem_panel.LSPostmortemPanel — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.postmortem_panel.LSPostmortemPanel._showOwnDeathInfo (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.postmortem_panel.LSPostmortemPanel — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.postmortem_panel.LSPostmortemPanel._showPlayerInfo (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.postmortem_panel.LSPostmortemPanel — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.postmortem_panel.LSPostmortemPanel._updateDeathInfo (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.postmortem_panel.LSPostmortemPanel — DECLARES_PROPERTY → last_stand.gui.scaleform.daapi.view.battle.postmortem_panel.LSPostmortemPanel._isLastPhase (Runtime property descriptor)
- last_stand.gui.scaleform.daapi.view.battle.postmortem_panel.LSPostmortemPanel — DECLARES_PROPERTY → last_stand.gui.scaleform.daapi.view.battle.postmortem_panel.LSPostmortemPanel._isRespawnEnabledOnServer (Runtime property descriptor)
- last_stand.gui.scaleform.daapi.view.battle.postmortem_panel.LSPostmortemPanel — INHERITS → last_stand.gui.scaleform.daapi.view.meta.PostmortemPanelMeta.PostmortemPanelMeta (Runtime class __bases__)
- last_stand.gui.scaleform.daapi.view.battle.postmortem_panel.PostmortemPanelMeta — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.postmortem_panel.PostmortemPanelMeta.as_setCanExitS (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.postmortem_panel.PostmortemPanelMeta — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.postmortem_panel.PostmortemPanelMeta.as_setHintDescrS (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.postmortem_panel.PostmortemPanelMeta — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.postmortem_panel.PostmortemPanelMeta.as_setHintTitleS (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.postmortem_panel.PostmortemPanelMeta — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.postmortem_panel.PostmortemPanelMeta.as_showRespawnIconS (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.postmortem_panel.PostmortemPanelMeta — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.postmortem_panel.PostmortemPanelMeta.as_showSpectatorPanelS (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.postmortem_panel.PostmortemPanelMeta — INHERITS → gui.Scaleform.daapi.view.battle.shared.postmortem_panel.PostmortemPanel (Runtime class __bases__)
- last_stand.gui.scaleform.daapi.view.battle.postmortem_panel — IMPORTS → gui.battle_control.avatar_getter (Runtime module namespace reference)
- last_stand.gui.scaleform.daapi.view.battle.postmortem_panel — IMPORTS → gui.impl.backport (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:33:30Z | runtime_introspection | Read-only REPL inventory: 40 symbols and 40 relationships.
