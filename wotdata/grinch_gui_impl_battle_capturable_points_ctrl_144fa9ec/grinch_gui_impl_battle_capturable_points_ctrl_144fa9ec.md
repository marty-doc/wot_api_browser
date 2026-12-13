# grinch.gui.impl.battle.capturable_points_ctrl runtime API

- Module: grinch.gui.impl.battle.capturable_points_ctrl
- Status: runtime_inspected
- Last researched (UTC): 2026-12-12T22:41:58Z
- Symbols: 89
- Resources: 0

## Runtime symbols

### grinch.gui.impl.battle.capturable_points_ctrl

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 33, 
  "attribute_names": [
    "BaseNameEnum", 
    "BigWorld", 
    "CAPTURABLE_POINT_NAME_MAP", 
    "Callable", 
    "CapturablePointEvent", 
    "CapturablePointNames", 
    "CapturablePointsCtrl", 
    "EVENT_BUS_SCOPE", 
    "EventPriority", 
    "EventsHandler", 
    "GRINCH_INVADER_COMPONENT", 
    "GrinchBaseCaptureModel", 
    "IBattleSessionProvider", 
    "List", 
    "Optional", 
    "TEAM_TO_TEAM_COLOR_ENUM_MAP", 
    "TYPE_CHECKING", 
    "TeamColorEnum", 
    "Teams", 
    "Tuple", 
    "absolute_import", 
    "avatar_getter", 
    "dependency", 
    "g_eventBus", 
    "getCapturablePointTransform", 
    "logger", 
    "logging"
  ]
}

### grinch.gui.impl.battle.capturable_points_ctrl.BaseNameEnum

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "A", 
    "B", 
    "C", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### grinch.gui.impl.battle.capturable_points_ctrl.Callable

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 17, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_registry", 
    "_gorg"
  ], 
  "bases": [
    "_abcoll.Callable", 
    "__builtin__.object"
  ]
}

### grinch.gui.impl.battle.capturable_points_ctrl.CapturablePointEvent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "CAPTURABLE_POINT_UPDATE", 
    "INIT_CAPTURABLE_POINT", 
    "UPDATE_REQUEST"
  ], 
  "bases": [
    "gui.shared.event_bus.SharedEvent"
  ]
}

### grinch.gui.impl.battle.capturable_points_ctrl.CapturablePointNames

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "ALL", 
    "CAPTURABLE_POINT_A", 
    "CAPTURABLE_POINT_B", 
    "CAPTURABLE_POINT_C"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### grinch.gui.impl.battle.capturable_points_ctrl.CapturablePointsCtrl

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 16, 
  "attribute_names": [
    "_getListeners", 
    "_initCapturablePointMarker", 
    "_sessionProvider", 
    "capturablePointsArray", 
    "dispose", 
    "fillCapturablePointsArray", 
    "getCapturablePointModel", 
    "initCapturablePoint", 
    "updateCapturablePointModel", 
    "updateMarkersCounter", 
    "updateProgressBar"
  ], 
  "bases": [
    "helpers.events_handler.EventsHandler"
  ]
}

### grinch.gui.impl.battle.capturable_points_ctrl.CapturablePointsCtrl._getListeners

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.battle.capturable_points_ctrl.CapturablePointsCtrl"
}

### grinch.gui.impl.battle.capturable_points_ctrl.CapturablePointsCtrl._initCapturablePointMarker

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.battle.capturable_points_ctrl.CapturablePointsCtrl"
}

### grinch.gui.impl.battle.capturable_points_ctrl.CapturablePointsCtrl.capturablePointsArray

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch.gui.impl.battle.capturable_points_ctrl.CapturablePointsCtrl"
}

### grinch.gui.impl.battle.capturable_points_ctrl.CapturablePointsCtrl.dispose

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.battle.capturable_points_ctrl.CapturablePointsCtrl"
}

### grinch.gui.impl.battle.capturable_points_ctrl.CapturablePointsCtrl.fillCapturablePointsArray

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.battle.capturable_points_ctrl.CapturablePointsCtrl"
}

### grinch.gui.impl.battle.capturable_points_ctrl.CapturablePointsCtrl.getCapturablePointModel

- Kind: method
- Signature: (self, capturablePointName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.battle.capturable_points_ctrl.CapturablePointsCtrl"
}

### grinch.gui.impl.battle.capturable_points_ctrl.CapturablePointsCtrl.initCapturablePoint

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.battle.capturable_points_ctrl.CapturablePointsCtrl"
}

### grinch.gui.impl.battle.capturable_points_ctrl.CapturablePointsCtrl.updateCapturablePointModel

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.battle.capturable_points_ctrl.CapturablePointsCtrl"
}

### grinch.gui.impl.battle.capturable_points_ctrl.CapturablePointsCtrl.updateMarkersCounter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.battle.capturable_points_ctrl.CapturablePointsCtrl"
}

### grinch.gui.impl.battle.capturable_points_ctrl.CapturablePointsCtrl.updateProgressBar

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.battle.capturable_points_ctrl.CapturablePointsCtrl"
}

### grinch.gui.impl.battle.capturable_points_ctrl.EVENT_BUS_SCOPE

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

### grinch.gui.impl.battle.capturable_points_ctrl.EventPriority

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "DEFAULT", 
    "HIGH", 
    "LOW", 
    "VERY_LOW"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### grinch.gui.impl.battle.capturable_points_ctrl.EventsHandler

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "_getCallbacks", 
    "_getEvents", 
    "_getListeners", 
    "_getRestrictions", 
    "_subscribe", 
    "_unsubscribe"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### grinch.gui.impl.battle.capturable_points_ctrl.EventsHandler._getCallbacks

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.battle.capturable_points_ctrl.EventsHandler"
}

### grinch.gui.impl.battle.capturable_points_ctrl.EventsHandler._getEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.battle.capturable_points_ctrl.EventsHandler"
}

### grinch.gui.impl.battle.capturable_points_ctrl.EventsHandler._getListeners

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.battle.capturable_points_ctrl.EventsHandler"
}

### grinch.gui.impl.battle.capturable_points_ctrl.EventsHandler._getRestrictions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.battle.capturable_points_ctrl.EventsHandler"
}

### grinch.gui.impl.battle.capturable_points_ctrl.EventsHandler._subscribe

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.battle.capturable_points_ctrl.EventsHandler"
}

### grinch.gui.impl.battle.capturable_points_ctrl.EventsHandler._unsubscribe

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.battle.capturable_points_ctrl.EventsHandler"
}

### grinch.gui.impl.battle.capturable_points_ctrl.GRINCH_INVADER_COMPONENT

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### grinch.gui.impl.battle.capturable_points_ctrl.GrinchBaseCaptureModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 23, 
  "attribute_names": [
    "_initialize", 
    "getActivePlayers", 
    "getCapturePercentage", 
    "getCapturingTeamColor", 
    "getEstSecondsLeft", 
    "getIsContestedByEnemy", 
    "getIsContestedByTurret", 
    "getMarkerType", 
    "getName", 
    "getOwnerTeamColor", 
    "marker", 
    "setActivePlayers", 
    "setCapturePercentage", 
    "setCapturingTeamColor", 
    "setEstSecondsLeft", 
    "setIsContestedByEnemy", 
    "setIsContestedByTurret", 
    "setName", 
    "setOwnerTeamColor"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

### grinch.gui.impl.battle.capturable_points_ctrl.GrinchBaseCaptureModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.battle.capturable_points_ctrl.GrinchBaseCaptureModel"
}

### grinch.gui.impl.battle.capturable_points_ctrl.GrinchBaseCaptureModel.getActivePlayers

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.battle.capturable_points_ctrl.GrinchBaseCaptureModel"
}

### grinch.gui.impl.battle.capturable_points_ctrl.GrinchBaseCaptureModel.getCapturePercentage

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.battle.capturable_points_ctrl.GrinchBaseCaptureModel"
}

### grinch.gui.impl.battle.capturable_points_ctrl.GrinchBaseCaptureModel.getCapturingTeamColor

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.battle.capturable_points_ctrl.GrinchBaseCaptureModel"
}

### grinch.gui.impl.battle.capturable_points_ctrl.GrinchBaseCaptureModel.getEstSecondsLeft

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.battle.capturable_points_ctrl.GrinchBaseCaptureModel"
}

### grinch.gui.impl.battle.capturable_points_ctrl.GrinchBaseCaptureModel.getIsContestedByEnemy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.battle.capturable_points_ctrl.GrinchBaseCaptureModel"
}

### grinch.gui.impl.battle.capturable_points_ctrl.GrinchBaseCaptureModel.getIsContestedByTurret

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.battle.capturable_points_ctrl.GrinchBaseCaptureModel"
}

### grinch.gui.impl.battle.capturable_points_ctrl.GrinchBaseCaptureModel.getMarkerType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.battle.capturable_points_ctrl.GrinchBaseCaptureModel"
}

### grinch.gui.impl.battle.capturable_points_ctrl.GrinchBaseCaptureModel.getName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.battle.capturable_points_ctrl.GrinchBaseCaptureModel"
}

### grinch.gui.impl.battle.capturable_points_ctrl.GrinchBaseCaptureModel.getOwnerTeamColor

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.battle.capturable_points_ctrl.GrinchBaseCaptureModel"
}

### grinch.gui.impl.battle.capturable_points_ctrl.GrinchBaseCaptureModel.marker

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch.gui.impl.battle.capturable_points_ctrl.GrinchBaseCaptureModel"
}

### grinch.gui.impl.battle.capturable_points_ctrl.GrinchBaseCaptureModel.setActivePlayers

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.battle.capturable_points_ctrl.GrinchBaseCaptureModel"
}

### grinch.gui.impl.battle.capturable_points_ctrl.GrinchBaseCaptureModel.setCapturePercentage

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.battle.capturable_points_ctrl.GrinchBaseCaptureModel"
}

### grinch.gui.impl.battle.capturable_points_ctrl.GrinchBaseCaptureModel.setCapturingTeamColor

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.battle.capturable_points_ctrl.GrinchBaseCaptureModel"
}

### grinch.gui.impl.battle.capturable_points_ctrl.GrinchBaseCaptureModel.setEstSecondsLeft

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.battle.capturable_points_ctrl.GrinchBaseCaptureModel"
}

### grinch.gui.impl.battle.capturable_points_ctrl.GrinchBaseCaptureModel.setIsContestedByEnemy

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.battle.capturable_points_ctrl.GrinchBaseCaptureModel"
}

### grinch.gui.impl.battle.capturable_points_ctrl.GrinchBaseCaptureModel.setIsContestedByTurret

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.battle.capturable_points_ctrl.GrinchBaseCaptureModel"
}

### grinch.gui.impl.battle.capturable_points_ctrl.GrinchBaseCaptureModel.setName

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.battle.capturable_points_ctrl.GrinchBaseCaptureModel"
}

### grinch.gui.impl.battle.capturable_points_ctrl.GrinchBaseCaptureModel.setOwnerTeamColor

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.battle.capturable_points_ctrl.GrinchBaseCaptureModel"
}

### grinch.gui.impl.battle.capturable_points_ctrl.IBattleSessionProvider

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

### grinch.gui.impl.battle.capturable_points_ctrl.IBattleSessionProvider.addArenaCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.battle.capturable_points_ctrl.IBattleSessionProvider"
}

### grinch.gui.impl.battle.capturable_points_ctrl.IBattleSessionProvider.addHitDirection

- Kind: method
- Signature: (self, hitDirYaw, attackerID, damage, isBlocked, critFlags, isHighExplosive, damagedID, attackReasonID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.battle.capturable_points_ctrl.IBattleSessionProvider"
}

### grinch.gui.impl.battle.capturable_points_ctrl.IBattleSessionProvider.addViewComponent

- Kind: method
- Signature: (self, componentID, component, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.battle.capturable_points_ctrl.IBattleSessionProvider"
}

### grinch.gui.impl.battle.capturable_points_ctrl.IBattleSessionProvider.arenaVisitor

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch.gui.impl.battle.capturable_points_ctrl.IBattleSessionProvider"
}

### grinch.gui.impl.battle.capturable_points_ctrl.IBattleSessionProvider.battleCache

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch.gui.impl.battle.capturable_points_ctrl.IBattleSessionProvider"
}

### grinch.gui.impl.battle.capturable_points_ctrl.IBattleSessionProvider.dynamic

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch.gui.impl.battle.capturable_points_ctrl.IBattleSessionProvider"
}

### grinch.gui.impl.battle.capturable_points_ctrl.IBattleSessionProvider.exit

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.battle.capturable_points_ctrl.IBattleSessionProvider"
}

### grinch.gui.impl.battle.capturable_points_ctrl.IBattleSessionProvider.getArenaDP

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.battle.capturable_points_ctrl.IBattleSessionProvider"
}

### grinch.gui.impl.battle.capturable_points_ctrl.IBattleSessionProvider.getCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.battle.capturable_points_ctrl.IBattleSessionProvider"
}

### grinch.gui.impl.battle.capturable_points_ctrl.IBattleSessionProvider.getExitResult

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.battle.capturable_points_ctrl.IBattleSessionProvider"
}

### grinch.gui.impl.battle.capturable_points_ctrl.IBattleSessionProvider.handleContexChatCommand

- Kind: method
- Signature: (self, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.battle.capturable_points_ctrl.IBattleSessionProvider"
}

### grinch.gui.impl.battle.capturable_points_ctrl.IBattleSessionProvider.handleShortcutChatCommand

- Kind: method
- Signature: (self, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.battle.capturable_points_ctrl.IBattleSessionProvider"
}

### grinch.gui.impl.battle.capturable_points_ctrl.IBattleSessionProvider.invalidateVehicleState

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.battle.capturable_points_ctrl.IBattleSessionProvider"
}

### grinch.gui.impl.battle.capturable_points_ctrl.IBattleSessionProvider.invitations

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch.gui.impl.battle.capturable_points_ctrl.IBattleSessionProvider"
}

### grinch.gui.impl.battle.capturable_points_ctrl.IBattleSessionProvider.isReplayPlaying

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch.gui.impl.battle.capturable_points_ctrl.IBattleSessionProvider"
}

### grinch.gui.impl.battle.capturable_points_ctrl.IBattleSessionProvider.movingToRespawnBase

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.battle.capturable_points_ctrl.IBattleSessionProvider"
}

### grinch.gui.impl.battle.capturable_points_ctrl.IBattleSessionProvider.registerViewComponents

- Kind: method
- Signature: (self, *data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.battle.capturable_points_ctrl.IBattleSessionProvider"
}

### grinch.gui.impl.battle.capturable_points_ctrl.IBattleSessionProvider.registerViewComponentsCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.battle.capturable_points_ctrl.IBattleSessionProvider"
}

### grinch.gui.impl.battle.capturable_points_ctrl.IBattleSessionProvider.removeArenaCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.battle.capturable_points_ctrl.IBattleSessionProvider"
}

### grinch.gui.impl.battle.capturable_points_ctrl.IBattleSessionProvider.removeViewComponent

- Kind: method
- Signature: (self, componentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.battle.capturable_points_ctrl.IBattleSessionProvider"
}

### grinch.gui.impl.battle.capturable_points_ctrl.IBattleSessionProvider.repairPointAction

- Kind: method
- Signature: (self, repairPointIndex, action, nextActionTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.battle.capturable_points_ctrl.IBattleSessionProvider"
}

### grinch.gui.impl.battle.capturable_points_ctrl.IBattleSessionProvider.sendRequest

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.battle.capturable_points_ctrl.IBattleSessionProvider"
}

### grinch.gui.impl.battle.capturable_points_ctrl.IBattleSessionProvider.setPlayerVehicle

- Kind: method
- Signature: (self, vID, vDesc)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.battle.capturable_points_ctrl.IBattleSessionProvider"
}

### grinch.gui.impl.battle.capturable_points_ctrl.IBattleSessionProvider.setVehicleHealth

- Kind: method
- Signature: (self, isPlayerVehicle, vehicleID, newHealth, attackerID, attackReasonID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.battle.capturable_points_ctrl.IBattleSessionProvider"
}

### grinch.gui.impl.battle.capturable_points_ctrl.IBattleSessionProvider.shared

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch.gui.impl.battle.capturable_points_ctrl.IBattleSessionProvider"
}

### grinch.gui.impl.battle.capturable_points_ctrl.IBattleSessionProvider.start

- Kind: method
- Signature: (self, setup)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.battle.capturable_points_ctrl.IBattleSessionProvider"
}

### grinch.gui.impl.battle.capturable_points_ctrl.IBattleSessionProvider.startVehicleVisual

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.battle.capturable_points_ctrl.IBattleSessionProvider"
}

### grinch.gui.impl.battle.capturable_points_ctrl.IBattleSessionProvider.stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.battle.capturable_points_ctrl.IBattleSessionProvider"
}

### grinch.gui.impl.battle.capturable_points_ctrl.IBattleSessionProvider.stopVehicleVisual

- Kind: method
- Signature: (self, vehicleID, isPlayerVehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.battle.capturable_points_ctrl.IBattleSessionProvider"
}

### grinch.gui.impl.battle.capturable_points_ctrl.IBattleSessionProvider.switchToPostmortem

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.battle.capturable_points_ctrl.IBattleSessionProvider"
}

### grinch.gui.impl.battle.capturable_points_ctrl.IBattleSessionProvider.switchVehicle

- Kind: method
- Signature: (self, vehicleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.battle.capturable_points_ctrl.IBattleSessionProvider"
}

### grinch.gui.impl.battle.capturable_points_ctrl.IBattleSessionProvider.updateAvatarPrivateStats

- Kind: method
- Signature: (self, stats)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.battle.capturable_points_ctrl.IBattleSessionProvider"
}

### grinch.gui.impl.battle.capturable_points_ctrl.IBattleSessionProvider.updateObservedVehicleData

- Kind: method
- Signature: (self, vID, extraData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.battle.capturable_points_ctrl.IBattleSessionProvider"
}

### grinch.gui.impl.battle.capturable_points_ctrl.IBattleSessionProvider.updateVehicleEffects

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.battle.capturable_points_ctrl.IBattleSessionProvider"
}

### grinch.gui.impl.battle.capturable_points_ctrl.IBattleSessionProvider.updateVehicleQuickShellChanger

- Kind: method
- Signature: (self, isActive)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.battle.capturable_points_ctrl.IBattleSessionProvider"
}

### grinch.gui.impl.battle.capturable_points_ctrl.List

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

### grinch.gui.impl.battle.capturable_points_ctrl.TYPE_CHECKING

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.bool"
}

### grinch.gui.impl.battle.capturable_points_ctrl.TeamColorEnum

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 15, 
  "attribute_names": [
    "BLUE", 
    "MAGENTA", 
    "NEUTRAL", 
    "YELLOW", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### grinch.gui.impl.battle.capturable_points_ctrl.Teams

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 23, 
  "attribute_names": [
    "BOTS", 
    "CYAN", 
    "MGNT", 
    "NONE", 
    "YELL", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.IntEnum"
  ]
}

### grinch.gui.impl.battle.capturable_points_ctrl.Tuple

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 19, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_generic_negative_cache", 
    "_abc_generic_negative_cache_version", 
    "_abc_registry", 
    "_gorg"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

### grinch.gui.impl.battle.capturable_points_ctrl.getCapturablePointTransform

- Kind: function
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### grinch.gui.impl.battle.capturable_points_ctrl.logger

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

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- grinch.gui.impl.battle.capturable_points_ctrl.BaseNameEnum — INHERITS → enum.Enum (Runtime class __bases__)
- grinch.gui.impl.battle.capturable_points_ctrl.Callable — INHERITS → __builtin__.object (Runtime class __bases__)
- grinch.gui.impl.battle.capturable_points_ctrl.Callable — INHERITS → _abcoll.Callable (Runtime class __bases__)
- grinch.gui.impl.battle.capturable_points_ctrl.CapturablePointEvent — INHERITS → gui.shared.event_bus.SharedEvent (Runtime class __bases__)
- grinch.gui.impl.battle.capturable_points_ctrl.CapturablePointNames — INHERITS → __builtin__.object (Runtime class __bases__)
- grinch.gui.impl.battle.capturable_points_ctrl.CapturablePointsCtrl — DECLARES_METHOD → grinch.gui.impl.battle.capturable_points_ctrl.CapturablePointsCtrl._getListeners (Runtime class dictionary)
- grinch.gui.impl.battle.capturable_points_ctrl.CapturablePointsCtrl — DECLARES_METHOD → grinch.gui.impl.battle.capturable_points_ctrl.CapturablePointsCtrl._initCapturablePointMarker (Runtime class dictionary)
- grinch.gui.impl.battle.capturable_points_ctrl.CapturablePointsCtrl — DECLARES_METHOD → grinch.gui.impl.battle.capturable_points_ctrl.CapturablePointsCtrl.dispose (Runtime class dictionary)
- grinch.gui.impl.battle.capturable_points_ctrl.CapturablePointsCtrl — DECLARES_METHOD → grinch.gui.impl.battle.capturable_points_ctrl.CapturablePointsCtrl.fillCapturablePointsArray (Runtime class dictionary)
- grinch.gui.impl.battle.capturable_points_ctrl.CapturablePointsCtrl — DECLARES_METHOD → grinch.gui.impl.battle.capturable_points_ctrl.CapturablePointsCtrl.getCapturablePointModel (Runtime class dictionary)
- grinch.gui.impl.battle.capturable_points_ctrl.CapturablePointsCtrl — DECLARES_METHOD → grinch.gui.impl.battle.capturable_points_ctrl.CapturablePointsCtrl.initCapturablePoint (Runtime class dictionary)
- grinch.gui.impl.battle.capturable_points_ctrl.CapturablePointsCtrl — DECLARES_METHOD → grinch.gui.impl.battle.capturable_points_ctrl.CapturablePointsCtrl.updateCapturablePointModel (Runtime class dictionary)
- grinch.gui.impl.battle.capturable_points_ctrl.CapturablePointsCtrl — DECLARES_METHOD → grinch.gui.impl.battle.capturable_points_ctrl.CapturablePointsCtrl.updateMarkersCounter (Runtime class dictionary)
- grinch.gui.impl.battle.capturable_points_ctrl.CapturablePointsCtrl — DECLARES_METHOD → grinch.gui.impl.battle.capturable_points_ctrl.CapturablePointsCtrl.updateProgressBar (Runtime class dictionary)
- grinch.gui.impl.battle.capturable_points_ctrl.CapturablePointsCtrl — DECLARES_PROPERTY → grinch.gui.impl.battle.capturable_points_ctrl.CapturablePointsCtrl.capturablePointsArray (Runtime property descriptor)
- grinch.gui.impl.battle.capturable_points_ctrl.CapturablePointsCtrl — INHERITS → helpers.events_handler.EventsHandler (Runtime class __bases__)
- grinch.gui.impl.battle.capturable_points_ctrl.EVENT_BUS_SCOPE — INHERITS → __builtin__.object (Runtime class __bases__)
- grinch.gui.impl.battle.capturable_points_ctrl.EventPriority — INHERITS → __builtin__.object (Runtime class __bases__)
- grinch.gui.impl.battle.capturable_points_ctrl.EventsHandler — DECLARES_METHOD → grinch.gui.impl.battle.capturable_points_ctrl.EventsHandler._getCallbacks (Runtime class dictionary)
- grinch.gui.impl.battle.capturable_points_ctrl.EventsHandler — DECLARES_METHOD → grinch.gui.impl.battle.capturable_points_ctrl.EventsHandler._getEvents (Runtime class dictionary)
- grinch.gui.impl.battle.capturable_points_ctrl.EventsHandler — DECLARES_METHOD → grinch.gui.impl.battle.capturable_points_ctrl.EventsHandler._getListeners (Runtime class dictionary)
- grinch.gui.impl.battle.capturable_points_ctrl.EventsHandler — DECLARES_METHOD → grinch.gui.impl.battle.capturable_points_ctrl.EventsHandler._getRestrictions (Runtime class dictionary)
- grinch.gui.impl.battle.capturable_points_ctrl.EventsHandler — DECLARES_METHOD → grinch.gui.impl.battle.capturable_points_ctrl.EventsHandler._subscribe (Runtime class dictionary)
- grinch.gui.impl.battle.capturable_points_ctrl.EventsHandler — DECLARES_METHOD → grinch.gui.impl.battle.capturable_points_ctrl.EventsHandler._unsubscribe (Runtime class dictionary)
- grinch.gui.impl.battle.capturable_points_ctrl.EventsHandler — INHERITS → __builtin__.object (Runtime class __bases__)
- grinch.gui.impl.battle.capturable_points_ctrl.GrinchBaseCaptureModel — DECLARES_METHOD → grinch.gui.impl.battle.capturable_points_ctrl.GrinchBaseCaptureModel._initialize (Runtime class dictionary)
- grinch.gui.impl.battle.capturable_points_ctrl.GrinchBaseCaptureModel — DECLARES_METHOD → grinch.gui.impl.battle.capturable_points_ctrl.GrinchBaseCaptureModel.getActivePlayers (Runtime class dictionary)
- grinch.gui.impl.battle.capturable_points_ctrl.GrinchBaseCaptureModel — DECLARES_METHOD → grinch.gui.impl.battle.capturable_points_ctrl.GrinchBaseCaptureModel.getCapturePercentage (Runtime class dictionary)
- grinch.gui.impl.battle.capturable_points_ctrl.GrinchBaseCaptureModel — DECLARES_METHOD → grinch.gui.impl.battle.capturable_points_ctrl.GrinchBaseCaptureModel.getCapturingTeamColor (Runtime class dictionary)
- grinch.gui.impl.battle.capturable_points_ctrl.GrinchBaseCaptureModel — DECLARES_METHOD → grinch.gui.impl.battle.capturable_points_ctrl.GrinchBaseCaptureModel.getEstSecondsLeft (Runtime class dictionary)
- grinch.gui.impl.battle.capturable_points_ctrl.GrinchBaseCaptureModel — DECLARES_METHOD → grinch.gui.impl.battle.capturable_points_ctrl.GrinchBaseCaptureModel.getIsContestedByEnemy (Runtime class dictionary)
- grinch.gui.impl.battle.capturable_points_ctrl.GrinchBaseCaptureModel — DECLARES_METHOD → grinch.gui.impl.battle.capturable_points_ctrl.GrinchBaseCaptureModel.getIsContestedByTurret (Runtime class dictionary)
- grinch.gui.impl.battle.capturable_points_ctrl.GrinchBaseCaptureModel — DECLARES_METHOD → grinch.gui.impl.battle.capturable_points_ctrl.GrinchBaseCaptureModel.getMarkerType (Runtime class dictionary)
- grinch.gui.impl.battle.capturable_points_ctrl.GrinchBaseCaptureModel — DECLARES_METHOD → grinch.gui.impl.battle.capturable_points_ctrl.GrinchBaseCaptureModel.getName (Runtime class dictionary)
- grinch.gui.impl.battle.capturable_points_ctrl.GrinchBaseCaptureModel — DECLARES_METHOD → grinch.gui.impl.battle.capturable_points_ctrl.GrinchBaseCaptureModel.getOwnerTeamColor (Runtime class dictionary)
- grinch.gui.impl.battle.capturable_points_ctrl.GrinchBaseCaptureModel — DECLARES_METHOD → grinch.gui.impl.battle.capturable_points_ctrl.GrinchBaseCaptureModel.setActivePlayers (Runtime class dictionary)
- grinch.gui.impl.battle.capturable_points_ctrl.GrinchBaseCaptureModel — DECLARES_METHOD → grinch.gui.impl.battle.capturable_points_ctrl.GrinchBaseCaptureModel.setCapturePercentage (Runtime class dictionary)
- grinch.gui.impl.battle.capturable_points_ctrl.GrinchBaseCaptureModel — DECLARES_METHOD → grinch.gui.impl.battle.capturable_points_ctrl.GrinchBaseCaptureModel.setCapturingTeamColor (Runtime class dictionary)
- grinch.gui.impl.battle.capturable_points_ctrl.GrinchBaseCaptureModel — DECLARES_METHOD → grinch.gui.impl.battle.capturable_points_ctrl.GrinchBaseCaptureModel.setEstSecondsLeft (Runtime class dictionary)
- grinch.gui.impl.battle.capturable_points_ctrl.GrinchBaseCaptureModel — DECLARES_METHOD → grinch.gui.impl.battle.capturable_points_ctrl.GrinchBaseCaptureModel.setIsContestedByEnemy (Runtime class dictionary)
- grinch.gui.impl.battle.capturable_points_ctrl.GrinchBaseCaptureModel — DECLARES_METHOD → grinch.gui.impl.battle.capturable_points_ctrl.GrinchBaseCaptureModel.setIsContestedByTurret (Runtime class dictionary)
- grinch.gui.impl.battle.capturable_points_ctrl.GrinchBaseCaptureModel — DECLARES_METHOD → grinch.gui.impl.battle.capturable_points_ctrl.GrinchBaseCaptureModel.setName (Runtime class dictionary)
- grinch.gui.impl.battle.capturable_points_ctrl.GrinchBaseCaptureModel — DECLARES_METHOD → grinch.gui.impl.battle.capturable_points_ctrl.GrinchBaseCaptureModel.setOwnerTeamColor (Runtime class dictionary)
- grinch.gui.impl.battle.capturable_points_ctrl.GrinchBaseCaptureModel — DECLARES_PROPERTY → grinch.gui.impl.battle.capturable_points_ctrl.GrinchBaseCaptureModel.marker (Runtime property descriptor)
- grinch.gui.impl.battle.capturable_points_ctrl.GrinchBaseCaptureModel — INHERITS → frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- grinch.gui.impl.battle.capturable_points_ctrl.IBattleSessionProvider — DECLARES_METHOD → grinch.gui.impl.battle.capturable_points_ctrl.IBattleSessionProvider.addArenaCtrl (Runtime class dictionary)
- grinch.gui.impl.battle.capturable_points_ctrl.IBattleSessionProvider — DECLARES_METHOD → grinch.gui.impl.battle.capturable_points_ctrl.IBattleSessionProvider.addHitDirection (Runtime class dictionary)
- grinch.gui.impl.battle.capturable_points_ctrl.IBattleSessionProvider — DECLARES_METHOD → grinch.gui.impl.battle.capturable_points_ctrl.IBattleSessionProvider.addViewComponent (Runtime class dictionary)
- grinch.gui.impl.battle.capturable_points_ctrl.IBattleSessionProvider — DECLARES_METHOD → grinch.gui.impl.battle.capturable_points_ctrl.IBattleSessionProvider.exit (Runtime class dictionary)
- grinch.gui.impl.battle.capturable_points_ctrl.IBattleSessionProvider — DECLARES_METHOD → grinch.gui.impl.battle.capturable_points_ctrl.IBattleSessionProvider.getArenaDP (Runtime class dictionary)
- grinch.gui.impl.battle.capturable_points_ctrl.IBattleSessionProvider — DECLARES_METHOD → grinch.gui.impl.battle.capturable_points_ctrl.IBattleSessionProvider.getCtx (Runtime class dictionary)
- grinch.gui.impl.battle.capturable_points_ctrl.IBattleSessionProvider — DECLARES_METHOD → grinch.gui.impl.battle.capturable_points_ctrl.IBattleSessionProvider.getExitResult (Runtime class dictionary)
- grinch.gui.impl.battle.capturable_points_ctrl.IBattleSessionProvider — DECLARES_METHOD → grinch.gui.impl.battle.capturable_points_ctrl.IBattleSessionProvider.handleContexChatCommand (Runtime class dictionary)
- grinch.gui.impl.battle.capturable_points_ctrl.IBattleSessionProvider — DECLARES_METHOD → grinch.gui.impl.battle.capturable_points_ctrl.IBattleSessionProvider.handleShortcutChatCommand (Runtime class dictionary)
- grinch.gui.impl.battle.capturable_points_ctrl.IBattleSessionProvider — DECLARES_METHOD → grinch.gui.impl.battle.capturable_points_ctrl.IBattleSessionProvider.invalidateVehicleState (Runtime class dictionary)
- grinch.gui.impl.battle.capturable_points_ctrl.IBattleSessionProvider — DECLARES_METHOD → grinch.gui.impl.battle.capturable_points_ctrl.IBattleSessionProvider.movingToRespawnBase (Runtime class dictionary)
- grinch.gui.impl.battle.capturable_points_ctrl.IBattleSessionProvider — DECLARES_METHOD → grinch.gui.impl.battle.capturable_points_ctrl.IBattleSessionProvider.registerViewComponents (Runtime class dictionary)
- grinch.gui.impl.battle.capturable_points_ctrl.IBattleSessionProvider — DECLARES_METHOD → grinch.gui.impl.battle.capturable_points_ctrl.IBattleSessionProvider.registerViewComponentsCtrl (Runtime class dictionary)
- grinch.gui.impl.battle.capturable_points_ctrl.IBattleSessionProvider — DECLARES_METHOD → grinch.gui.impl.battle.capturable_points_ctrl.IBattleSessionProvider.removeArenaCtrl (Runtime class dictionary)
- grinch.gui.impl.battle.capturable_points_ctrl.IBattleSessionProvider — DECLARES_METHOD → grinch.gui.impl.battle.capturable_points_ctrl.IBattleSessionProvider.removeViewComponent (Runtime class dictionary)
- grinch.gui.impl.battle.capturable_points_ctrl.IBattleSessionProvider — DECLARES_METHOD → grinch.gui.impl.battle.capturable_points_ctrl.IBattleSessionProvider.repairPointAction (Runtime class dictionary)
- grinch.gui.impl.battle.capturable_points_ctrl.IBattleSessionProvider — DECLARES_METHOD → grinch.gui.impl.battle.capturable_points_ctrl.IBattleSessionProvider.sendRequest (Runtime class dictionary)
- grinch.gui.impl.battle.capturable_points_ctrl.IBattleSessionProvider — DECLARES_METHOD → grinch.gui.impl.battle.capturable_points_ctrl.IBattleSessionProvider.setPlayerVehicle (Runtime class dictionary)
- grinch.gui.impl.battle.capturable_points_ctrl.IBattleSessionProvider — DECLARES_METHOD → grinch.gui.impl.battle.capturable_points_ctrl.IBattleSessionProvider.setVehicleHealth (Runtime class dictionary)
- grinch.gui.impl.battle.capturable_points_ctrl.IBattleSessionProvider — DECLARES_METHOD → grinch.gui.impl.battle.capturable_points_ctrl.IBattleSessionProvider.start (Runtime class dictionary)
- grinch.gui.impl.battle.capturable_points_ctrl.IBattleSessionProvider — DECLARES_METHOD → grinch.gui.impl.battle.capturable_points_ctrl.IBattleSessionProvider.startVehicleVisual (Runtime class dictionary)
- grinch.gui.impl.battle.capturable_points_ctrl.IBattleSessionProvider — DECLARES_METHOD → grinch.gui.impl.battle.capturable_points_ctrl.IBattleSessionProvider.stop (Runtime class dictionary)
- grinch.gui.impl.battle.capturable_points_ctrl.IBattleSessionProvider — DECLARES_METHOD → grinch.gui.impl.battle.capturable_points_ctrl.IBattleSessionProvider.stopVehicleVisual (Runtime class dictionary)
- grinch.gui.impl.battle.capturable_points_ctrl.IBattleSessionProvider — DECLARES_METHOD → grinch.gui.impl.battle.capturable_points_ctrl.IBattleSessionProvider.switchToPostmortem (Runtime class dictionary)
- grinch.gui.impl.battle.capturable_points_ctrl.IBattleSessionProvider — DECLARES_METHOD → grinch.gui.impl.battle.capturable_points_ctrl.IBattleSessionProvider.switchVehicle (Runtime class dictionary)
- grinch.gui.impl.battle.capturable_points_ctrl.IBattleSessionProvider — DECLARES_METHOD → grinch.gui.impl.battle.capturable_points_ctrl.IBattleSessionProvider.updateAvatarPrivateStats (Runtime class dictionary)
- grinch.gui.impl.battle.capturable_points_ctrl.IBattleSessionProvider — DECLARES_METHOD → grinch.gui.impl.battle.capturable_points_ctrl.IBattleSessionProvider.updateObservedVehicleData (Runtime class dictionary)
- grinch.gui.impl.battle.capturable_points_ctrl.IBattleSessionProvider — DECLARES_METHOD → grinch.gui.impl.battle.capturable_points_ctrl.IBattleSessionProvider.updateVehicleEffects (Runtime class dictionary)
- grinch.gui.impl.battle.capturable_points_ctrl.IBattleSessionProvider — DECLARES_METHOD → grinch.gui.impl.battle.capturable_points_ctrl.IBattleSessionProvider.updateVehicleQuickShellChanger (Runtime class dictionary)
- grinch.gui.impl.battle.capturable_points_ctrl.IBattleSessionProvider — DECLARES_PROPERTY → grinch.gui.impl.battle.capturable_points_ctrl.IBattleSessionProvider.arenaVisitor (Runtime property descriptor)
- grinch.gui.impl.battle.capturable_points_ctrl.IBattleSessionProvider — DECLARES_PROPERTY → grinch.gui.impl.battle.capturable_points_ctrl.IBattleSessionProvider.battleCache (Runtime property descriptor)
- grinch.gui.impl.battle.capturable_points_ctrl.IBattleSessionProvider — DECLARES_PROPERTY → grinch.gui.impl.battle.capturable_points_ctrl.IBattleSessionProvider.dynamic (Runtime property descriptor)
- grinch.gui.impl.battle.capturable_points_ctrl.IBattleSessionProvider — DECLARES_PROPERTY → grinch.gui.impl.battle.capturable_points_ctrl.IBattleSessionProvider.invitations (Runtime property descriptor)
- grinch.gui.impl.battle.capturable_points_ctrl.IBattleSessionProvider — DECLARES_PROPERTY → grinch.gui.impl.battle.capturable_points_ctrl.IBattleSessionProvider.isReplayPlaying (Runtime property descriptor)
- grinch.gui.impl.battle.capturable_points_ctrl.IBattleSessionProvider — DECLARES_PROPERTY → grinch.gui.impl.battle.capturable_points_ctrl.IBattleSessionProvider.shared (Runtime property descriptor)
- grinch.gui.impl.battle.capturable_points_ctrl.IBattleSessionProvider — INHERITS → __builtin__.object (Runtime class __bases__)
- grinch.gui.impl.battle.capturable_points_ctrl.List — INHERITS → __builtin__.list (Runtime class __bases__)
- grinch.gui.impl.battle.capturable_points_ctrl.List — INHERITS → typing.MutableSequence (Runtime class __bases__)
- grinch.gui.impl.battle.capturable_points_ctrl.TeamColorEnum — INHERITS → enum.Enum (Runtime class __bases__)
- grinch.gui.impl.battle.capturable_points_ctrl.Teams — INHERITS → enum.IntEnum (Runtime class __bases__)
- grinch.gui.impl.battle.capturable_points_ctrl.Tuple — INHERITS → __builtin__.tuple (Runtime class __bases__)
- grinch.gui.impl.battle.capturable_points_ctrl — EXPOSES_RUNTIME_INSTANCE → BWLogging.BWLogger (Instance found in module global namespace)
- grinch.gui.impl.battle.capturable_points_ctrl — IMPORTS → BigWorld (Runtime module namespace reference)
- grinch.gui.impl.battle.capturable_points_ctrl — IMPORTS → gui.battle_control.avatar_getter (Runtime module namespace reference)
- grinch.gui.impl.battle.capturable_points_ctrl — IMPORTS → helpers.dependency (Runtime module namespace reference)
- grinch.gui.impl.battle.capturable_points_ctrl — IMPORTS → logging (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-12T22:41:58Z | runtime_introspection | Read-only REPL inventory: 89 symbols and 91 relationships.
