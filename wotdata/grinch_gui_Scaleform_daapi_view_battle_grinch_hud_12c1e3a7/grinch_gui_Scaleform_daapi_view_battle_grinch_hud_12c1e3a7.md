# grinch.gui.Scaleform.daapi.view.battle.grinch_hud runtime API

- Module: grinch.gui.Scaleform.daapi.view.battle.grinch_hud
- Status: runtime_inspected
- Last researched (UTC): 2026-12-12T22:42:10Z
- Symbols: 119
- Resources: 0

## Runtime symbols

### grinch.gui.Scaleform.daapi.view.battle.grinch_hud

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 25, 
  "attribute_names": [
    "ARENA_PERIOD", 
    "BigWorld", 
    "BotNamingType", 
    "GrinchHud", 
    "GrinchHudComponent", 
    "GrinchHudView", 
    "IAbstractPeriodView", 
    "IArenaLoadCtrlListener", 
    "IBattleSessionProvider", 
    "IGuiLoader", 
    "InjectComponentAdaptor", 
    "LocalizableBotName", 
    "R", 
    "_logger", 
    "absolute_import", 
    "dependency", 
    "getMasterVehicleInfo", 
    "isMastersSlave", 
    "logging"
  ]
}

### grinch.gui.Scaleform.daapi.view.battle.grinch_hud.ARENA_PERIOD

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "AFTERBATTLE", 
    "BATTLE", 
    "IDLE", 
    "PREBATTLE", 
    "WAITING"
  ], 
  "bases": []
}

### grinch.gui.Scaleform.daapi.view.battle.grinch_hud.BotNamingType

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
  "attribute_names": [
    "CONFIG_TYPE", 
    "CREW_MEMBER", 
    "CUSTOM", 
    "DEFAULT", 
    "MASTER", 
    "VEHICLE_MODEL", 
    "_descriptions", 
    "_parseDict", 
    "parse"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### grinch.gui.Scaleform.daapi.view.battle.grinch_hud.BotNamingType.parse

- Kind: method
- Signature: (cls, typeString)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.grinch_hud.BotNamingType"
}

### grinch.gui.Scaleform.daapi.view.battle.grinch_hud.GrinchHud

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_makeInjectView", 
    "_sessionProvider", 
    "arenaLoadCompleted", 
    "setPeriod"
  ], 
  "bases": [
    "gui.Scaleform.framework.entities.inject_component_adaptor.InjectComponentAdaptor", 
    "gui.battle_control.controllers.period_ctrl.IAbstractPeriodView", 
    "gui.battle_control.controllers.arena_load_ctrl.IArenaLoadCtrlListener"
  ]
}

### grinch.gui.Scaleform.daapi.view.battle.grinch_hud.GrinchHud._makeInjectView

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.grinch_hud.GrinchHud"
}

### grinch.gui.Scaleform.daapi.view.battle.grinch_hud.GrinchHud.arenaLoadCompleted

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.grinch_hud.GrinchHud"
}

### grinch.gui.Scaleform.daapi.view.battle.grinch_hud.GrinchHud.setPeriod

- Kind: method
- Signature: (self, period)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.grinch_hud.GrinchHud"
}

### grinch.gui.Scaleform.daapi.view.battle.grinch_hud.GrinchHudComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "GRINCH_HUD_R", 
    "gui", 
    "hud"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### grinch.gui.Scaleform.daapi.view.battle.grinch_hud.GrinchHudComponent.hud

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.grinch_hud.GrinchHudComponent"
}

### grinch.gui.Scaleform.daapi.view.battle.grinch_hud.GrinchHudView

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 45, 
  "attribute_names": [
    "_GrinchHudView__abilitiesPanelCtrl", 
    "_GrinchHudView__capturablePointsCtrl", 
    "_GrinchHudView__initDamageIndicatorModel", 
    "_GrinchHudView__initHomebaseMarkerModel", 
    "_GrinchHudView__initTeamScoreModel", 
    "_GrinchHudView__missileHudCtrl", 
    "_GrinchHudView__onTeamPresentsPointsUpdated", 
    "_GrinchHudView__onTeamScoreUpdated", 
    "_GrinchHudView__onVehiclePointsUpdated", 
    "_GrinchHudView__onVehicleStateUpdated", 
    "_GrinchHudView__playersPanelCtrl", 
    "_GrinchHudView__setArenaPeriodPanelState", 
    "_GrinchHudView__setup", 
    "_GrinchHudView__tankPanelCtrl", 
    "_GrinchHudView__teamGuiOrder", 
    "_GrinchHudView__teamSortKey", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_finalize", 
    "_getEvents", 
    "_getListeners", 
    "_hasCapturableBases", 
    "_onArenaPeriodChange", 
    "_onHomebaseMarkerEvent", 
    "_onLoading", 
    "_onTurretDeployEvent", 
    "_onTurretStacksUpdatedEvent", 
    "_updateHint", 
    "addHitDirection", 
    "arenaLoadCompleted", 
    "haveMissileEquipment", 
    "hideHint", 
    "hideHitDirection", 
    "sessionProvider", 
    "showHint", 
    "updateMarkersCounter", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_impl.ViewImpl", 
    "gui.shared.utils.MethodsRules.MethodsRules"
  ]
}

### grinch.gui.Scaleform.daapi.view.battle.grinch_hud.GrinchHudView._GrinchHudView__initDamageIndicatorModel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.grinch_hud.GrinchHudView"
}

### grinch.gui.Scaleform.daapi.view.battle.grinch_hud.GrinchHudView._GrinchHudView__initHomebaseMarkerModel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.grinch_hud.GrinchHudView"
}

### grinch.gui.Scaleform.daapi.view.battle.grinch_hud.GrinchHudView._GrinchHudView__initTeamScoreModel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.grinch_hud.GrinchHudView"
}

### grinch.gui.Scaleform.daapi.view.battle.grinch_hud.GrinchHudView._GrinchHudView__onTeamPresentsPointsUpdated

- Kind: method
- Signature: (self, presentsDelivered, presentsLost, presentsOnBase)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.grinch_hud.GrinchHudView"
}

### grinch.gui.Scaleform.daapi.view.battle.grinch_hud.GrinchHudView._GrinchHudView__onTeamScoreUpdated

- Kind: method
- Signature: (self, score)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.grinch_hud.GrinchHudView"
}

### grinch.gui.Scaleform.daapi.view.battle.grinch_hud.GrinchHudView._GrinchHudView__onVehiclePointsUpdated

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.grinch_hud.GrinchHudView"
}

### grinch.gui.Scaleform.daapi.view.battle.grinch_hud.GrinchHudView._GrinchHudView__onVehicleStateUpdated

- Kind: method
- Signature: (self, state, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.grinch_hud.GrinchHudView"
}

### grinch.gui.Scaleform.daapi.view.battle.grinch_hud.GrinchHudView._GrinchHudView__setArenaPeriodPanelState

- Kind: method
- Signature: (self, arenaPeriod)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.grinch_hud.GrinchHudView"
}

### grinch.gui.Scaleform.daapi.view.battle.grinch_hud.GrinchHudView._GrinchHudView__setup

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.grinch_hud.GrinchHudView"
}

### grinch.gui.Scaleform.daapi.view.battle.grinch_hud.GrinchHudView._GrinchHudView__teamSortKey

- Kind: method
- Signature: (self, item)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.grinch_hud.GrinchHudView"
}

### grinch.gui.Scaleform.daapi.view.battle.grinch_hud.GrinchHudView._finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.grinch_hud.GrinchHudView"
}

### grinch.gui.Scaleform.daapi.view.battle.grinch_hud.GrinchHudView._getEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.grinch_hud.GrinchHudView"
}

### grinch.gui.Scaleform.daapi.view.battle.grinch_hud.GrinchHudView._getListeners

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.grinch_hud.GrinchHudView"
}

### grinch.gui.Scaleform.daapi.view.battle.grinch_hud.GrinchHudView._hasCapturableBases

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.grinch_hud.GrinchHudView"
}

### grinch.gui.Scaleform.daapi.view.battle.grinch_hud.GrinchHudView._onArenaPeriodChange

- Kind: method
- Signature: (self, arenaPeriod, _, __, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.grinch_hud.GrinchHudView"
}

### grinch.gui.Scaleform.daapi.view.battle.grinch_hud.GrinchHudView._onHomebaseMarkerEvent

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.grinch_hud.GrinchHudView"
}

### grinch.gui.Scaleform.daapi.view.battle.grinch_hud.GrinchHudView._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.grinch_hud.GrinchHudView"
}

### grinch.gui.Scaleform.daapi.view.battle.grinch_hud.GrinchHudView._onTurretDeployEvent

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.grinch_hud.GrinchHudView"
}

### grinch.gui.Scaleform.daapi.view.battle.grinch_hud.GrinchHudView._onTurretStacksUpdatedEvent

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.grinch_hud.GrinchHudView"
}

### grinch.gui.Scaleform.daapi.view.battle.grinch_hud.GrinchHudView._updateHint

- Kind: method
- Signature: (self, text, subtext, hasBanner, countdown, icon)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.grinch_hud.GrinchHudView"
}

### grinch.gui.Scaleform.daapi.view.battle.grinch_hud.GrinchHudView.addHitDirection

- Kind: method
- Signature: (self, idx, attackerMatrix, isPenetration)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.grinch_hud.GrinchHudView"
}

### grinch.gui.Scaleform.daapi.view.battle.grinch_hud.GrinchHudView.arenaLoadCompleted

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.grinch_hud.GrinchHudView"
}

### grinch.gui.Scaleform.daapi.view.battle.grinch_hud.GrinchHudView.haveMissileEquipment

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.grinch_hud.GrinchHudView"
}

### grinch.gui.Scaleform.daapi.view.battle.grinch_hud.GrinchHudView.hideHint

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.grinch_hud.GrinchHudView"
}

### grinch.gui.Scaleform.daapi.view.battle.grinch_hud.GrinchHudView.hideHitDirection

- Kind: method
- Signature: (self, idx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.grinch_hud.GrinchHudView"
}

### grinch.gui.Scaleform.daapi.view.battle.grinch_hud.GrinchHudView.showHint

- Kind: method
- Signature: (self, text, subtext, hasBanner, showCountdown, countdown, icon)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.grinch_hud.GrinchHudView"
}

### grinch.gui.Scaleform.daapi.view.battle.grinch_hud.GrinchHudView.updateMarkersCounter

- Kind: method
- Signature: (self, model)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.grinch_hud.GrinchHudView"
}

### grinch.gui.Scaleform.daapi.view.battle.grinch_hud.GrinchHudView.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.grinch_hud.GrinchHudView"
}

### grinch.gui.Scaleform.daapi.view.battle.grinch_hud.IAbstractPeriodView

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "hideCountdown", 
    "hideTotalTime", 
    "setAdditionalInfo", 
    "setCountdown", 
    "setPeriod", 
    "setState", 
    "setTotalTime", 
    "updateBattleCtx"
  ], 
  "bases": [
    "gui.battle_control.controllers.period_ctrl.IPlayersPanelsSwitcher"
  ]
}

### grinch.gui.Scaleform.daapi.view.battle.grinch_hud.IAbstractPeriodView.hideCountdown

- Kind: method
- Signature: (self, state, speed)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.grinch_hud.IAbstractPeriodView"
}

### grinch.gui.Scaleform.daapi.view.battle.grinch_hud.IAbstractPeriodView.hideTotalTime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.grinch_hud.IAbstractPeriodView"
}

### grinch.gui.Scaleform.daapi.view.battle.grinch_hud.IAbstractPeriodView.setAdditionalInfo

- Kind: method
- Signature: (self, additionalInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.grinch_hud.IAbstractPeriodView"
}

### grinch.gui.Scaleform.daapi.view.battle.grinch_hud.IAbstractPeriodView.setCountdown

- Kind: method
- Signature: (self, state, timeLeft)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.grinch_hud.IAbstractPeriodView"
}

### grinch.gui.Scaleform.daapi.view.battle.grinch_hud.IAbstractPeriodView.setPeriod

- Kind: method
- Signature: (self, period)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.grinch_hud.IAbstractPeriodView"
}

### grinch.gui.Scaleform.daapi.view.battle.grinch_hud.IAbstractPeriodView.setState

- Kind: method
- Signature: (self, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.grinch_hud.IAbstractPeriodView"
}

### grinch.gui.Scaleform.daapi.view.battle.grinch_hud.IAbstractPeriodView.setTotalTime

- Kind: method
- Signature: (self, totalTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.grinch_hud.IAbstractPeriodView"
}

### grinch.gui.Scaleform.daapi.view.battle.grinch_hud.IAbstractPeriodView.updateBattleCtx

- Kind: method
- Signature: (self, battleCtx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.grinch_hud.IAbstractPeriodView"
}

### grinch.gui.Scaleform.daapi.view.battle.grinch_hud.IArenaLoadCtrlListener

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "arenaLoadCompleted"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### grinch.gui.Scaleform.daapi.view.battle.grinch_hud.IArenaLoadCtrlListener.arenaLoadCompleted

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.grinch_hud.IArenaLoadCtrlListener"
}

### grinch.gui.Scaleform.daapi.view.battle.grinch_hud.IBattleSessionProvider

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

### grinch.gui.Scaleform.daapi.view.battle.grinch_hud.IBattleSessionProvider.addArenaCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.grinch_hud.IBattleSessionProvider"
}

### grinch.gui.Scaleform.daapi.view.battle.grinch_hud.IBattleSessionProvider.addHitDirection

- Kind: method
- Signature: (self, hitDirYaw, attackerID, damage, isBlocked, critFlags, isHighExplosive, damagedID, attackReasonID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.grinch_hud.IBattleSessionProvider"
}

### grinch.gui.Scaleform.daapi.view.battle.grinch_hud.IBattleSessionProvider.addViewComponent

- Kind: method
- Signature: (self, componentID, component, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.grinch_hud.IBattleSessionProvider"
}

### grinch.gui.Scaleform.daapi.view.battle.grinch_hud.IBattleSessionProvider.arenaVisitor

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.grinch_hud.IBattleSessionProvider"
}

### grinch.gui.Scaleform.daapi.view.battle.grinch_hud.IBattleSessionProvider.battleCache

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.grinch_hud.IBattleSessionProvider"
}

### grinch.gui.Scaleform.daapi.view.battle.grinch_hud.IBattleSessionProvider.dynamic

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.grinch_hud.IBattleSessionProvider"
}

### grinch.gui.Scaleform.daapi.view.battle.grinch_hud.IBattleSessionProvider.exit

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.grinch_hud.IBattleSessionProvider"
}

### grinch.gui.Scaleform.daapi.view.battle.grinch_hud.IBattleSessionProvider.getArenaDP

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.grinch_hud.IBattleSessionProvider"
}

### grinch.gui.Scaleform.daapi.view.battle.grinch_hud.IBattleSessionProvider.getCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.grinch_hud.IBattleSessionProvider"
}

### grinch.gui.Scaleform.daapi.view.battle.grinch_hud.IBattleSessionProvider.getExitResult

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.grinch_hud.IBattleSessionProvider"
}

### grinch.gui.Scaleform.daapi.view.battle.grinch_hud.IBattleSessionProvider.handleContexChatCommand

- Kind: method
- Signature: (self, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.grinch_hud.IBattleSessionProvider"
}

### grinch.gui.Scaleform.daapi.view.battle.grinch_hud.IBattleSessionProvider.handleShortcutChatCommand

- Kind: method
- Signature: (self, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.grinch_hud.IBattleSessionProvider"
}

### grinch.gui.Scaleform.daapi.view.battle.grinch_hud.IBattleSessionProvider.invalidateVehicleState

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.grinch_hud.IBattleSessionProvider"
}

### grinch.gui.Scaleform.daapi.view.battle.grinch_hud.IBattleSessionProvider.invitations

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.grinch_hud.IBattleSessionProvider"
}

### grinch.gui.Scaleform.daapi.view.battle.grinch_hud.IBattleSessionProvider.isReplayPlaying

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.grinch_hud.IBattleSessionProvider"
}

### grinch.gui.Scaleform.daapi.view.battle.grinch_hud.IBattleSessionProvider.movingToRespawnBase

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.grinch_hud.IBattleSessionProvider"
}

### grinch.gui.Scaleform.daapi.view.battle.grinch_hud.IBattleSessionProvider.registerViewComponents

- Kind: method
- Signature: (self, *data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.grinch_hud.IBattleSessionProvider"
}

### grinch.gui.Scaleform.daapi.view.battle.grinch_hud.IBattleSessionProvider.registerViewComponentsCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.grinch_hud.IBattleSessionProvider"
}

### grinch.gui.Scaleform.daapi.view.battle.grinch_hud.IBattleSessionProvider.removeArenaCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.grinch_hud.IBattleSessionProvider"
}

### grinch.gui.Scaleform.daapi.view.battle.grinch_hud.IBattleSessionProvider.removeViewComponent

- Kind: method
- Signature: (self, componentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.grinch_hud.IBattleSessionProvider"
}

### grinch.gui.Scaleform.daapi.view.battle.grinch_hud.IBattleSessionProvider.repairPointAction

- Kind: method
- Signature: (self, repairPointIndex, action, nextActionTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.grinch_hud.IBattleSessionProvider"
}

### grinch.gui.Scaleform.daapi.view.battle.grinch_hud.IBattleSessionProvider.sendRequest

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.grinch_hud.IBattleSessionProvider"
}

### grinch.gui.Scaleform.daapi.view.battle.grinch_hud.IBattleSessionProvider.setPlayerVehicle

- Kind: method
- Signature: (self, vID, vDesc)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.grinch_hud.IBattleSessionProvider"
}

### grinch.gui.Scaleform.daapi.view.battle.grinch_hud.IBattleSessionProvider.setVehicleHealth

- Kind: method
- Signature: (self, isPlayerVehicle, vehicleID, newHealth, attackerID, attackReasonID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.grinch_hud.IBattleSessionProvider"
}

### grinch.gui.Scaleform.daapi.view.battle.grinch_hud.IBattleSessionProvider.shared

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.grinch_hud.IBattleSessionProvider"
}

### grinch.gui.Scaleform.daapi.view.battle.grinch_hud.IBattleSessionProvider.start

- Kind: method
- Signature: (self, setup)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.grinch_hud.IBattleSessionProvider"
}

### grinch.gui.Scaleform.daapi.view.battle.grinch_hud.IBattleSessionProvider.startVehicleVisual

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.grinch_hud.IBattleSessionProvider"
}

### grinch.gui.Scaleform.daapi.view.battle.grinch_hud.IBattleSessionProvider.stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.grinch_hud.IBattleSessionProvider"
}

### grinch.gui.Scaleform.daapi.view.battle.grinch_hud.IBattleSessionProvider.stopVehicleVisual

- Kind: method
- Signature: (self, vehicleID, isPlayerVehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.grinch_hud.IBattleSessionProvider"
}

### grinch.gui.Scaleform.daapi.view.battle.grinch_hud.IBattleSessionProvider.switchToPostmortem

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.grinch_hud.IBattleSessionProvider"
}

### grinch.gui.Scaleform.daapi.view.battle.grinch_hud.IBattleSessionProvider.switchVehicle

- Kind: method
- Signature: (self, vehicleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.grinch_hud.IBattleSessionProvider"
}

### grinch.gui.Scaleform.daapi.view.battle.grinch_hud.IBattleSessionProvider.updateAvatarPrivateStats

- Kind: method
- Signature: (self, stats)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.grinch_hud.IBattleSessionProvider"
}

### grinch.gui.Scaleform.daapi.view.battle.grinch_hud.IBattleSessionProvider.updateObservedVehicleData

- Kind: method
- Signature: (self, vID, extraData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.grinch_hud.IBattleSessionProvider"
}

### grinch.gui.Scaleform.daapi.view.battle.grinch_hud.IBattleSessionProvider.updateVehicleEffects

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.grinch_hud.IBattleSessionProvider"
}

### grinch.gui.Scaleform.daapi.view.battle.grinch_hud.IBattleSessionProvider.updateVehicleQuickShellChanger

- Kind: method
- Signature: (self, isActive)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.grinch_hud.IBattleSessionProvider"
}

### grinch.gui.Scaleform.daapi.view.battle.grinch_hud.IGuiLoader

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "entitiesFactory", 
    "fini", 
    "formatters", 
    "init", 
    "layoutManager", 
    "resourceManager", 
    "scale", 
    "systemLocale", 
    "tutorial", 
    "uiLogger", 
    "windowsManager"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### grinch.gui.Scaleform.daapi.view.battle.grinch_hud.IGuiLoader.entitiesFactory

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.grinch_hud.IGuiLoader"
}

### grinch.gui.Scaleform.daapi.view.battle.grinch_hud.IGuiLoader.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.grinch_hud.IGuiLoader"
}

### grinch.gui.Scaleform.daapi.view.battle.grinch_hud.IGuiLoader.formatters

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.grinch_hud.IGuiLoader"
}

### grinch.gui.Scaleform.daapi.view.battle.grinch_hud.IGuiLoader.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.grinch_hud.IGuiLoader"
}

### grinch.gui.Scaleform.daapi.view.battle.grinch_hud.IGuiLoader.layoutManager

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.grinch_hud.IGuiLoader"
}

### grinch.gui.Scaleform.daapi.view.battle.grinch_hud.IGuiLoader.resourceManager

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.grinch_hud.IGuiLoader"
}

### grinch.gui.Scaleform.daapi.view.battle.grinch_hud.IGuiLoader.scale

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.grinch_hud.IGuiLoader"
}

### grinch.gui.Scaleform.daapi.view.battle.grinch_hud.IGuiLoader.systemLocale

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.grinch_hud.IGuiLoader"
}

### grinch.gui.Scaleform.daapi.view.battle.grinch_hud.IGuiLoader.tutorial

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.grinch_hud.IGuiLoader"
}

### grinch.gui.Scaleform.daapi.view.battle.grinch_hud.IGuiLoader.uiLogger

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.grinch_hud.IGuiLoader"
}

### grinch.gui.Scaleform.daapi.view.battle.grinch_hud.IGuiLoader.windowsManager

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.grinch_hud.IGuiLoader"
}

### grinch.gui.Scaleform.daapi.view.battle.grinch_hud.InjectComponentAdaptor

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 21, 
  "attribute_names": [
    "_InjectComponentAdaptor__gui", 
    "_InjectComponentAdaptor__injected", 
    "_InjectComponentAdaptor__onViewStatusChanged", 
    "_InjectComponentAdaptor__view", 
    "_addInjectContentListeners", 
    "_createInjectView", 
    "_destroyInjected", 
    "_dispose", 
    "_injectView", 
    "_makeInjectView", 
    "_onPopulate", 
    "_populate", 
    "_removeInjectContentListeners", 
    "getInjectView", 
    "isFlashComponentRegistered", 
    "registerFlashComponent", 
    "unregisterFlashComponent"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.meta.InjectComponentMeta.InjectComponentMeta"
  ]
}

### grinch.gui.Scaleform.daapi.view.battle.grinch_hud.InjectComponentAdaptor._InjectComponentAdaptor__onViewStatusChanged

- Kind: method
- Signature: (self, status)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.grinch_hud.InjectComponentAdaptor"
}

### grinch.gui.Scaleform.daapi.view.battle.grinch_hud.InjectComponentAdaptor._addInjectContentListeners

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.grinch_hud.InjectComponentAdaptor"
}

### grinch.gui.Scaleform.daapi.view.battle.grinch_hud.InjectComponentAdaptor._createInjectView

- Kind: method
- Signature: (self, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.grinch_hud.InjectComponentAdaptor"
}

### grinch.gui.Scaleform.daapi.view.battle.grinch_hud.InjectComponentAdaptor._destroyInjected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.grinch_hud.InjectComponentAdaptor"
}

### grinch.gui.Scaleform.daapi.view.battle.grinch_hud.InjectComponentAdaptor._dispose

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.grinch_hud.InjectComponentAdaptor"
}

### grinch.gui.Scaleform.daapi.view.battle.grinch_hud.InjectComponentAdaptor._injectView

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.grinch_hud.InjectComponentAdaptor"
}

### grinch.gui.Scaleform.daapi.view.battle.grinch_hud.InjectComponentAdaptor._makeInjectView

- Kind: method
- Signature: (self, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.grinch_hud.InjectComponentAdaptor"
}

### grinch.gui.Scaleform.daapi.view.battle.grinch_hud.InjectComponentAdaptor._onPopulate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.grinch_hud.InjectComponentAdaptor"
}

### grinch.gui.Scaleform.daapi.view.battle.grinch_hud.InjectComponentAdaptor._populate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.grinch_hud.InjectComponentAdaptor"
}

### grinch.gui.Scaleform.daapi.view.battle.grinch_hud.InjectComponentAdaptor._removeInjectContentListeners

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.grinch_hud.InjectComponentAdaptor"
}

### grinch.gui.Scaleform.daapi.view.battle.grinch_hud.InjectComponentAdaptor.getInjectView

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.grinch_hud.InjectComponentAdaptor"
}

### grinch.gui.Scaleform.daapi.view.battle.grinch_hud.InjectComponentAdaptor.isFlashComponentRegistered

- Kind: method
- Signature: (self, alias)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.grinch_hud.InjectComponentAdaptor"
}

### grinch.gui.Scaleform.daapi.view.battle.grinch_hud.InjectComponentAdaptor.registerFlashComponent

- Kind: method
- Signature: (self, component, alias, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.grinch_hud.InjectComponentAdaptor"
}

### grinch.gui.Scaleform.daapi.view.battle.grinch_hud.InjectComponentAdaptor.unregisterFlashComponent

- Kind: method
- Signature: (self, alias)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.grinch_hud.InjectComponentAdaptor"
}

### grinch.gui.Scaleform.daapi.view.battle.grinch_hud.LocalizableBotName

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "CONFIGS", 
    "create", 
    "parse"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### grinch.gui.Scaleform.daapi.view.battle.grinch_hud.LocalizableBotName.create

- Kind: method
- Signature: (namingType, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.grinch_hud.LocalizableBotName"
}

### grinch.gui.Scaleform.daapi.view.battle.grinch_hud.LocalizableBotName.parse

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.grinch_hud.LocalizableBotName"
}

### grinch.gui.Scaleform.daapi.view.battle.grinch_hud._logger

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

### grinch.gui.Scaleform.daapi.view.battle.grinch_hud.getMasterVehicleInfo

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### grinch.gui.Scaleform.daapi.view.battle.grinch_hud.isMastersSlave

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

- grinch.gui.Scaleform.daapi.view.battle.grinch_hud.BotNamingType — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.battle.grinch_hud.BotNamingType.parse (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.grinch_hud.BotNamingType — INHERITS → __builtin__.object (Runtime class __bases__)
- grinch.gui.Scaleform.daapi.view.battle.grinch_hud.GrinchHudComponent — DECLARES_PROPERTY → grinch.gui.Scaleform.daapi.view.battle.grinch_hud.GrinchHudComponent.hud (Runtime property descriptor)
- grinch.gui.Scaleform.daapi.view.battle.grinch_hud.GrinchHudComponent — INHERITS → __builtin__.object (Runtime class __bases__)
- grinch.gui.Scaleform.daapi.view.battle.grinch_hud.GrinchHudView — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.battle.grinch_hud.GrinchHudView._GrinchHudView__initDamageIndicatorModel (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.grinch_hud.GrinchHudView — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.battle.grinch_hud.GrinchHudView._GrinchHudView__initHomebaseMarkerModel (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.grinch_hud.GrinchHudView — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.battle.grinch_hud.GrinchHudView._GrinchHudView__initTeamScoreModel (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.grinch_hud.GrinchHudView — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.battle.grinch_hud.GrinchHudView._GrinchHudView__onTeamPresentsPointsUpdated (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.grinch_hud.GrinchHudView — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.battle.grinch_hud.GrinchHudView._GrinchHudView__onTeamScoreUpdated (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.grinch_hud.GrinchHudView — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.battle.grinch_hud.GrinchHudView._GrinchHudView__onVehiclePointsUpdated (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.grinch_hud.GrinchHudView — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.battle.grinch_hud.GrinchHudView._GrinchHudView__onVehicleStateUpdated (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.grinch_hud.GrinchHudView — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.battle.grinch_hud.GrinchHudView._GrinchHudView__setArenaPeriodPanelState (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.grinch_hud.GrinchHudView — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.battle.grinch_hud.GrinchHudView._GrinchHudView__setup (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.grinch_hud.GrinchHudView — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.battle.grinch_hud.GrinchHudView._GrinchHudView__teamSortKey (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.grinch_hud.GrinchHudView — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.battle.grinch_hud.GrinchHudView._finalize (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.grinch_hud.GrinchHudView — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.battle.grinch_hud.GrinchHudView._getEvents (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.grinch_hud.GrinchHudView — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.battle.grinch_hud.GrinchHudView._getListeners (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.grinch_hud.GrinchHudView — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.battle.grinch_hud.GrinchHudView._hasCapturableBases (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.grinch_hud.GrinchHudView — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.battle.grinch_hud.GrinchHudView._onArenaPeriodChange (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.grinch_hud.GrinchHudView — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.battle.grinch_hud.GrinchHudView._onHomebaseMarkerEvent (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.grinch_hud.GrinchHudView — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.battle.grinch_hud.GrinchHudView._onLoading (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.grinch_hud.GrinchHudView — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.battle.grinch_hud.GrinchHudView._onTurretDeployEvent (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.grinch_hud.GrinchHudView — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.battle.grinch_hud.GrinchHudView._onTurretStacksUpdatedEvent (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.grinch_hud.GrinchHudView — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.battle.grinch_hud.GrinchHudView._updateHint (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.grinch_hud.GrinchHudView — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.battle.grinch_hud.GrinchHudView.addHitDirection (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.grinch_hud.GrinchHudView — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.battle.grinch_hud.GrinchHudView.arenaLoadCompleted (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.grinch_hud.GrinchHudView — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.battle.grinch_hud.GrinchHudView.haveMissileEquipment (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.grinch_hud.GrinchHudView — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.battle.grinch_hud.GrinchHudView.hideHint (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.grinch_hud.GrinchHudView — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.battle.grinch_hud.GrinchHudView.hideHitDirection (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.grinch_hud.GrinchHudView — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.battle.grinch_hud.GrinchHudView.showHint (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.grinch_hud.GrinchHudView — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.battle.grinch_hud.GrinchHudView.updateMarkersCounter (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.grinch_hud.GrinchHudView — DECLARES_PROPERTY → grinch.gui.Scaleform.daapi.view.battle.grinch_hud.GrinchHudView.viewModel (Runtime property descriptor)
- grinch.gui.Scaleform.daapi.view.battle.grinch_hud.GrinchHudView — INHERITS → gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- grinch.gui.Scaleform.daapi.view.battle.grinch_hud.GrinchHudView — INHERITS → gui.shared.utils.MethodsRules.MethodsRules (Runtime class __bases__)
- grinch.gui.Scaleform.daapi.view.battle.grinch_hud.GrinchHud — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.battle.grinch_hud.GrinchHud._makeInjectView (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.grinch_hud.GrinchHud — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.battle.grinch_hud.GrinchHud.arenaLoadCompleted (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.grinch_hud.GrinchHud — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.battle.grinch_hud.GrinchHud.setPeriod (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.grinch_hud.GrinchHud — INHERITS → gui.Scaleform.framework.entities.inject_component_adaptor.InjectComponentAdaptor (Runtime class __bases__)
- grinch.gui.Scaleform.daapi.view.battle.grinch_hud.GrinchHud — INHERITS → gui.battle_control.controllers.arena_load_ctrl.IArenaLoadCtrlListener (Runtime class __bases__)
- grinch.gui.Scaleform.daapi.view.battle.grinch_hud.GrinchHud — INHERITS → gui.battle_control.controllers.period_ctrl.IAbstractPeriodView (Runtime class __bases__)
- grinch.gui.Scaleform.daapi.view.battle.grinch_hud.IAbstractPeriodView — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.battle.grinch_hud.IAbstractPeriodView.hideCountdown (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.grinch_hud.IAbstractPeriodView — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.battle.grinch_hud.IAbstractPeriodView.hideTotalTime (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.grinch_hud.IAbstractPeriodView — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.battle.grinch_hud.IAbstractPeriodView.setAdditionalInfo (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.grinch_hud.IAbstractPeriodView — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.battle.grinch_hud.IAbstractPeriodView.setCountdown (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.grinch_hud.IAbstractPeriodView — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.battle.grinch_hud.IAbstractPeriodView.setPeriod (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.grinch_hud.IAbstractPeriodView — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.battle.grinch_hud.IAbstractPeriodView.setState (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.grinch_hud.IAbstractPeriodView — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.battle.grinch_hud.IAbstractPeriodView.setTotalTime (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.grinch_hud.IAbstractPeriodView — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.battle.grinch_hud.IAbstractPeriodView.updateBattleCtx (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.grinch_hud.IAbstractPeriodView — INHERITS → gui.battle_control.controllers.period_ctrl.IPlayersPanelsSwitcher (Runtime class __bases__)
- grinch.gui.Scaleform.daapi.view.battle.grinch_hud.IArenaLoadCtrlListener — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.battle.grinch_hud.IArenaLoadCtrlListener.arenaLoadCompleted (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.grinch_hud.IArenaLoadCtrlListener — INHERITS → __builtin__.object (Runtime class __bases__)
- grinch.gui.Scaleform.daapi.view.battle.grinch_hud.IBattleSessionProvider — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.battle.grinch_hud.IBattleSessionProvider.addArenaCtrl (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.grinch_hud.IBattleSessionProvider — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.battle.grinch_hud.IBattleSessionProvider.addHitDirection (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.grinch_hud.IBattleSessionProvider — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.battle.grinch_hud.IBattleSessionProvider.addViewComponent (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.grinch_hud.IBattleSessionProvider — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.battle.grinch_hud.IBattleSessionProvider.exit (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.grinch_hud.IBattleSessionProvider — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.battle.grinch_hud.IBattleSessionProvider.getArenaDP (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.grinch_hud.IBattleSessionProvider — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.battle.grinch_hud.IBattleSessionProvider.getCtx (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.grinch_hud.IBattleSessionProvider — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.battle.grinch_hud.IBattleSessionProvider.getExitResult (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.grinch_hud.IBattleSessionProvider — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.battle.grinch_hud.IBattleSessionProvider.handleContexChatCommand (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.grinch_hud.IBattleSessionProvider — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.battle.grinch_hud.IBattleSessionProvider.handleShortcutChatCommand (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.grinch_hud.IBattleSessionProvider — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.battle.grinch_hud.IBattleSessionProvider.invalidateVehicleState (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.grinch_hud.IBattleSessionProvider — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.battle.grinch_hud.IBattleSessionProvider.movingToRespawnBase (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.grinch_hud.IBattleSessionProvider — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.battle.grinch_hud.IBattleSessionProvider.registerViewComponents (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.grinch_hud.IBattleSessionProvider — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.battle.grinch_hud.IBattleSessionProvider.registerViewComponentsCtrl (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.grinch_hud.IBattleSessionProvider — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.battle.grinch_hud.IBattleSessionProvider.removeArenaCtrl (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.grinch_hud.IBattleSessionProvider — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.battle.grinch_hud.IBattleSessionProvider.removeViewComponent (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.grinch_hud.IBattleSessionProvider — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.battle.grinch_hud.IBattleSessionProvider.repairPointAction (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.grinch_hud.IBattleSessionProvider — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.battle.grinch_hud.IBattleSessionProvider.sendRequest (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.grinch_hud.IBattleSessionProvider — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.battle.grinch_hud.IBattleSessionProvider.setPlayerVehicle (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.grinch_hud.IBattleSessionProvider — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.battle.grinch_hud.IBattleSessionProvider.setVehicleHealth (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.grinch_hud.IBattleSessionProvider — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.battle.grinch_hud.IBattleSessionProvider.start (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.grinch_hud.IBattleSessionProvider — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.battle.grinch_hud.IBattleSessionProvider.startVehicleVisual (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.grinch_hud.IBattleSessionProvider — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.battle.grinch_hud.IBattleSessionProvider.stop (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.grinch_hud.IBattleSessionProvider — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.battle.grinch_hud.IBattleSessionProvider.stopVehicleVisual (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.grinch_hud.IBattleSessionProvider — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.battle.grinch_hud.IBattleSessionProvider.switchToPostmortem (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.grinch_hud.IBattleSessionProvider — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.battle.grinch_hud.IBattleSessionProvider.switchVehicle (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.grinch_hud.IBattleSessionProvider — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.battle.grinch_hud.IBattleSessionProvider.updateAvatarPrivateStats (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.grinch_hud.IBattleSessionProvider — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.battle.grinch_hud.IBattleSessionProvider.updateObservedVehicleData (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.grinch_hud.IBattleSessionProvider — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.battle.grinch_hud.IBattleSessionProvider.updateVehicleEffects (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.grinch_hud.IBattleSessionProvider — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.battle.grinch_hud.IBattleSessionProvider.updateVehicleQuickShellChanger (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.grinch_hud.IBattleSessionProvider — DECLARES_PROPERTY → grinch.gui.Scaleform.daapi.view.battle.grinch_hud.IBattleSessionProvider.arenaVisitor (Runtime property descriptor)
- grinch.gui.Scaleform.daapi.view.battle.grinch_hud.IBattleSessionProvider — DECLARES_PROPERTY → grinch.gui.Scaleform.daapi.view.battle.grinch_hud.IBattleSessionProvider.battleCache (Runtime property descriptor)
- grinch.gui.Scaleform.daapi.view.battle.grinch_hud.IBattleSessionProvider — DECLARES_PROPERTY → grinch.gui.Scaleform.daapi.view.battle.grinch_hud.IBattleSessionProvider.dynamic (Runtime property descriptor)
- grinch.gui.Scaleform.daapi.view.battle.grinch_hud.IBattleSessionProvider — DECLARES_PROPERTY → grinch.gui.Scaleform.daapi.view.battle.grinch_hud.IBattleSessionProvider.invitations (Runtime property descriptor)
- grinch.gui.Scaleform.daapi.view.battle.grinch_hud.IBattleSessionProvider — DECLARES_PROPERTY → grinch.gui.Scaleform.daapi.view.battle.grinch_hud.IBattleSessionProvider.isReplayPlaying (Runtime property descriptor)
- grinch.gui.Scaleform.daapi.view.battle.grinch_hud.IBattleSessionProvider — DECLARES_PROPERTY → grinch.gui.Scaleform.daapi.view.battle.grinch_hud.IBattleSessionProvider.shared (Runtime property descriptor)
- grinch.gui.Scaleform.daapi.view.battle.grinch_hud.IBattleSessionProvider — INHERITS → __builtin__.object (Runtime class __bases__)
- grinch.gui.Scaleform.daapi.view.battle.grinch_hud.IGuiLoader — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.battle.grinch_hud.IGuiLoader.fini (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.grinch_hud.IGuiLoader — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.battle.grinch_hud.IGuiLoader.init (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.grinch_hud.IGuiLoader — DECLARES_PROPERTY → grinch.gui.Scaleform.daapi.view.battle.grinch_hud.IGuiLoader.entitiesFactory (Runtime property descriptor)
- grinch.gui.Scaleform.daapi.view.battle.grinch_hud.IGuiLoader — DECLARES_PROPERTY → grinch.gui.Scaleform.daapi.view.battle.grinch_hud.IGuiLoader.formatters (Runtime property descriptor)
- grinch.gui.Scaleform.daapi.view.battle.grinch_hud.IGuiLoader — DECLARES_PROPERTY → grinch.gui.Scaleform.daapi.view.battle.grinch_hud.IGuiLoader.layoutManager (Runtime property descriptor)
- grinch.gui.Scaleform.daapi.view.battle.grinch_hud.IGuiLoader — DECLARES_PROPERTY → grinch.gui.Scaleform.daapi.view.battle.grinch_hud.IGuiLoader.resourceManager (Runtime property descriptor)
- grinch.gui.Scaleform.daapi.view.battle.grinch_hud.IGuiLoader — DECLARES_PROPERTY → grinch.gui.Scaleform.daapi.view.battle.grinch_hud.IGuiLoader.scale (Runtime property descriptor)
- grinch.gui.Scaleform.daapi.view.battle.grinch_hud.IGuiLoader — DECLARES_PROPERTY → grinch.gui.Scaleform.daapi.view.battle.grinch_hud.IGuiLoader.systemLocale (Runtime property descriptor)
- grinch.gui.Scaleform.daapi.view.battle.grinch_hud.IGuiLoader — DECLARES_PROPERTY → grinch.gui.Scaleform.daapi.view.battle.grinch_hud.IGuiLoader.tutorial (Runtime property descriptor)
- grinch.gui.Scaleform.daapi.view.battle.grinch_hud.IGuiLoader — DECLARES_PROPERTY → grinch.gui.Scaleform.daapi.view.battle.grinch_hud.IGuiLoader.uiLogger (Runtime property descriptor)
- grinch.gui.Scaleform.daapi.view.battle.grinch_hud.IGuiLoader — DECLARES_PROPERTY → grinch.gui.Scaleform.daapi.view.battle.grinch_hud.IGuiLoader.windowsManager (Runtime property descriptor)
- grinch.gui.Scaleform.daapi.view.battle.grinch_hud.IGuiLoader — INHERITS → __builtin__.object (Runtime class __bases__)
- grinch.gui.Scaleform.daapi.view.battle.grinch_hud.InjectComponentAdaptor — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.battle.grinch_hud.InjectComponentAdaptor._InjectComponentAdaptor__onViewStatusChanged (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.grinch_hud.InjectComponentAdaptor — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.battle.grinch_hud.InjectComponentAdaptor._addInjectContentListeners (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.grinch_hud.InjectComponentAdaptor — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.battle.grinch_hud.InjectComponentAdaptor._createInjectView (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.grinch_hud.InjectComponentAdaptor — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.battle.grinch_hud.InjectComponentAdaptor._destroyInjected (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.grinch_hud.InjectComponentAdaptor — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.battle.grinch_hud.InjectComponentAdaptor._dispose (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.grinch_hud.InjectComponentAdaptor — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.battle.grinch_hud.InjectComponentAdaptor._makeInjectView (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.grinch_hud.InjectComponentAdaptor — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.battle.grinch_hud.InjectComponentAdaptor._onPopulate (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.grinch_hud.InjectComponentAdaptor — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.battle.grinch_hud.InjectComponentAdaptor._populate (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.grinch_hud.InjectComponentAdaptor — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.battle.grinch_hud.InjectComponentAdaptor._removeInjectContentListeners (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.grinch_hud.InjectComponentAdaptor — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.battle.grinch_hud.InjectComponentAdaptor.getInjectView (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.grinch_hud.InjectComponentAdaptor — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.battle.grinch_hud.InjectComponentAdaptor.isFlashComponentRegistered (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.grinch_hud.InjectComponentAdaptor — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.battle.grinch_hud.InjectComponentAdaptor.registerFlashComponent (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.grinch_hud.InjectComponentAdaptor — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.battle.grinch_hud.InjectComponentAdaptor.unregisterFlashComponent (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.grinch_hud.InjectComponentAdaptor — DECLARES_PROPERTY → grinch.gui.Scaleform.daapi.view.battle.grinch_hud.InjectComponentAdaptor._injectView (Runtime property descriptor)
- grinch.gui.Scaleform.daapi.view.battle.grinch_hud.InjectComponentAdaptor — INHERITS → gui.Scaleform.daapi.view.meta.InjectComponentMeta.InjectComponentMeta (Runtime class __bases__)
- grinch.gui.Scaleform.daapi.view.battle.grinch_hud.LocalizableBotName — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.battle.grinch_hud.LocalizableBotName.create (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.grinch_hud.LocalizableBotName — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.battle.grinch_hud.LocalizableBotName.parse (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.grinch_hud.LocalizableBotName — INHERITS → __builtin__.object (Runtime class __bases__)
- grinch.gui.Scaleform.daapi.view.battle.grinch_hud — EXPOSES_RUNTIME_INSTANCE → BWLogging.BWLogger (Instance found in module global namespace)
- grinch.gui.Scaleform.daapi.view.battle.grinch_hud — IMPORTS → BigWorld (Runtime module namespace reference)
- grinch.gui.Scaleform.daapi.view.battle.grinch_hud — IMPORTS → helpers.dependency (Runtime module namespace reference)
- grinch.gui.Scaleform.daapi.view.battle.grinch_hud — IMPORTS → logging (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-12T22:42:10Z | runtime_introspection | Read-only REPL inventory: 119 symbols and 121 relationships.
