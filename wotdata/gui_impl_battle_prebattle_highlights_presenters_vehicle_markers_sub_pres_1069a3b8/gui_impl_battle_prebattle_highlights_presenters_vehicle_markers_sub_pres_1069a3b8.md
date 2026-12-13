# gui.impl.battle.prebattle_highlights.presenters.vehicle_markers_sub_presenter runtime API

- Module: gui.impl.battle.prebattle_highlights.presenters.vehicle_markers_sub_presenter
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:20:33Z
- Symbols: 84
- Resources: 0

## Runtime symbols

### gui.impl.battle.prebattle_highlights.presenters.vehicle_markers_sub_presenter

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 24, 
  "attribute_names": [
    "BigWorld", 
    "IBattleSessionProvider", 
    "MARKER_X_FACTOR", 
    "MARKER_Y_FACTOR", 
    "Math", 
    "PrebattleHighlightsMarkerModel", 
    "SubModelPresenter", 
    "VehicleMarkersSubPresenter", 
    "WGMarkerPositionController", 
    "absolute_import", 
    "avatar_getter", 
    "constants", 
    "dependency", 
    "fillPrestigeEmblemModel", 
    "isPremium", 
    "nations", 
    "typing", 
    "vehicles"
  ]
}

### gui.impl.battle.prebattle_highlights.presenters.vehicle_markers_sub_presenter.IBattleSessionProvider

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

### gui.impl.battle.prebattle_highlights.presenters.vehicle_markers_sub_presenter.IBattleSessionProvider.addArenaCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.prebattle_highlights.presenters.vehicle_markers_sub_presenter.IBattleSessionProvider"
}

### gui.impl.battle.prebattle_highlights.presenters.vehicle_markers_sub_presenter.IBattleSessionProvider.addHitDirection

- Kind: method
- Signature: (self, hitDirYaw, attackerID, damage, isBlocked, critFlags, isHighExplosive, damagedID, attackReasonID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.prebattle_highlights.presenters.vehicle_markers_sub_presenter.IBattleSessionProvider"
}

### gui.impl.battle.prebattle_highlights.presenters.vehicle_markers_sub_presenter.IBattleSessionProvider.addViewComponent

- Kind: method
- Signature: (self, componentID, component, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.prebattle_highlights.presenters.vehicle_markers_sub_presenter.IBattleSessionProvider"
}

### gui.impl.battle.prebattle_highlights.presenters.vehicle_markers_sub_presenter.IBattleSessionProvider.arenaVisitor

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.battle.prebattle_highlights.presenters.vehicle_markers_sub_presenter.IBattleSessionProvider"
}

### gui.impl.battle.prebattle_highlights.presenters.vehicle_markers_sub_presenter.IBattleSessionProvider.battleCache

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.battle.prebattle_highlights.presenters.vehicle_markers_sub_presenter.IBattleSessionProvider"
}

### gui.impl.battle.prebattle_highlights.presenters.vehicle_markers_sub_presenter.IBattleSessionProvider.dynamic

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.battle.prebattle_highlights.presenters.vehicle_markers_sub_presenter.IBattleSessionProvider"
}

### gui.impl.battle.prebattle_highlights.presenters.vehicle_markers_sub_presenter.IBattleSessionProvider.exit

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.prebattle_highlights.presenters.vehicle_markers_sub_presenter.IBattleSessionProvider"
}

### gui.impl.battle.prebattle_highlights.presenters.vehicle_markers_sub_presenter.IBattleSessionProvider.getArenaDP

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.prebattle_highlights.presenters.vehicle_markers_sub_presenter.IBattleSessionProvider"
}

### gui.impl.battle.prebattle_highlights.presenters.vehicle_markers_sub_presenter.IBattleSessionProvider.getCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.prebattle_highlights.presenters.vehicle_markers_sub_presenter.IBattleSessionProvider"
}

### gui.impl.battle.prebattle_highlights.presenters.vehicle_markers_sub_presenter.IBattleSessionProvider.getExitResult

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.prebattle_highlights.presenters.vehicle_markers_sub_presenter.IBattleSessionProvider"
}

### gui.impl.battle.prebattle_highlights.presenters.vehicle_markers_sub_presenter.IBattleSessionProvider.handleContexChatCommand

- Kind: method
- Signature: (self, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.prebattle_highlights.presenters.vehicle_markers_sub_presenter.IBattleSessionProvider"
}

### gui.impl.battle.prebattle_highlights.presenters.vehicle_markers_sub_presenter.IBattleSessionProvider.handleShortcutChatCommand

- Kind: method
- Signature: (self, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.prebattle_highlights.presenters.vehicle_markers_sub_presenter.IBattleSessionProvider"
}

### gui.impl.battle.prebattle_highlights.presenters.vehicle_markers_sub_presenter.IBattleSessionProvider.invalidateVehicleState

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.prebattle_highlights.presenters.vehicle_markers_sub_presenter.IBattleSessionProvider"
}

### gui.impl.battle.prebattle_highlights.presenters.vehicle_markers_sub_presenter.IBattleSessionProvider.invitations

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.battle.prebattle_highlights.presenters.vehicle_markers_sub_presenter.IBattleSessionProvider"
}

### gui.impl.battle.prebattle_highlights.presenters.vehicle_markers_sub_presenter.IBattleSessionProvider.isReplayPlaying

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.battle.prebattle_highlights.presenters.vehicle_markers_sub_presenter.IBattleSessionProvider"
}

### gui.impl.battle.prebattle_highlights.presenters.vehicle_markers_sub_presenter.IBattleSessionProvider.movingToRespawnBase

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.prebattle_highlights.presenters.vehicle_markers_sub_presenter.IBattleSessionProvider"
}

### gui.impl.battle.prebattle_highlights.presenters.vehicle_markers_sub_presenter.IBattleSessionProvider.registerViewComponents

- Kind: method
- Signature: (self, *data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.prebattle_highlights.presenters.vehicle_markers_sub_presenter.IBattleSessionProvider"
}

### gui.impl.battle.prebattle_highlights.presenters.vehicle_markers_sub_presenter.IBattleSessionProvider.registerViewComponentsCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.prebattle_highlights.presenters.vehicle_markers_sub_presenter.IBattleSessionProvider"
}

### gui.impl.battle.prebattle_highlights.presenters.vehicle_markers_sub_presenter.IBattleSessionProvider.removeArenaCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.prebattle_highlights.presenters.vehicle_markers_sub_presenter.IBattleSessionProvider"
}

### gui.impl.battle.prebattle_highlights.presenters.vehicle_markers_sub_presenter.IBattleSessionProvider.removeViewComponent

- Kind: method
- Signature: (self, componentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.prebattle_highlights.presenters.vehicle_markers_sub_presenter.IBattleSessionProvider"
}

### gui.impl.battle.prebattle_highlights.presenters.vehicle_markers_sub_presenter.IBattleSessionProvider.repairPointAction

- Kind: method
- Signature: (self, repairPointIndex, action, nextActionTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.prebattle_highlights.presenters.vehicle_markers_sub_presenter.IBattleSessionProvider"
}

### gui.impl.battle.prebattle_highlights.presenters.vehicle_markers_sub_presenter.IBattleSessionProvider.sendRequest

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.prebattle_highlights.presenters.vehicle_markers_sub_presenter.IBattleSessionProvider"
}

### gui.impl.battle.prebattle_highlights.presenters.vehicle_markers_sub_presenter.IBattleSessionProvider.setPlayerVehicle

- Kind: method
- Signature: (self, vID, vDesc)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.prebattle_highlights.presenters.vehicle_markers_sub_presenter.IBattleSessionProvider"
}

### gui.impl.battle.prebattle_highlights.presenters.vehicle_markers_sub_presenter.IBattleSessionProvider.setVehicleHealth

- Kind: method
- Signature: (self, isPlayerVehicle, vehicleID, newHealth, attackerID, attackReasonID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.prebattle_highlights.presenters.vehicle_markers_sub_presenter.IBattleSessionProvider"
}

### gui.impl.battle.prebattle_highlights.presenters.vehicle_markers_sub_presenter.IBattleSessionProvider.shared

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.battle.prebattle_highlights.presenters.vehicle_markers_sub_presenter.IBattleSessionProvider"
}

### gui.impl.battle.prebattle_highlights.presenters.vehicle_markers_sub_presenter.IBattleSessionProvider.start

- Kind: method
- Signature: (self, setup)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.prebattle_highlights.presenters.vehicle_markers_sub_presenter.IBattleSessionProvider"
}

### gui.impl.battle.prebattle_highlights.presenters.vehicle_markers_sub_presenter.IBattleSessionProvider.startVehicleVisual

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.prebattle_highlights.presenters.vehicle_markers_sub_presenter.IBattleSessionProvider"
}

### gui.impl.battle.prebattle_highlights.presenters.vehicle_markers_sub_presenter.IBattleSessionProvider.stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.prebattle_highlights.presenters.vehicle_markers_sub_presenter.IBattleSessionProvider"
}

### gui.impl.battle.prebattle_highlights.presenters.vehicle_markers_sub_presenter.IBattleSessionProvider.stopVehicleVisual

- Kind: method
- Signature: (self, vehicleID, isPlayerVehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.prebattle_highlights.presenters.vehicle_markers_sub_presenter.IBattleSessionProvider"
}

### gui.impl.battle.prebattle_highlights.presenters.vehicle_markers_sub_presenter.IBattleSessionProvider.switchToPostmortem

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.prebattle_highlights.presenters.vehicle_markers_sub_presenter.IBattleSessionProvider"
}

### gui.impl.battle.prebattle_highlights.presenters.vehicle_markers_sub_presenter.IBattleSessionProvider.switchVehicle

- Kind: method
- Signature: (self, vehicleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.prebattle_highlights.presenters.vehicle_markers_sub_presenter.IBattleSessionProvider"
}

### gui.impl.battle.prebattle_highlights.presenters.vehicle_markers_sub_presenter.IBattleSessionProvider.updateAvatarPrivateStats

- Kind: method
- Signature: (self, stats)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.prebattle_highlights.presenters.vehicle_markers_sub_presenter.IBattleSessionProvider"
}

### gui.impl.battle.prebattle_highlights.presenters.vehicle_markers_sub_presenter.IBattleSessionProvider.updateObservedVehicleData

- Kind: method
- Signature: (self, vID, extraData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.prebattle_highlights.presenters.vehicle_markers_sub_presenter.IBattleSessionProvider"
}

### gui.impl.battle.prebattle_highlights.presenters.vehicle_markers_sub_presenter.IBattleSessionProvider.updateVehicleEffects

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.prebattle_highlights.presenters.vehicle_markers_sub_presenter.IBattleSessionProvider"
}

### gui.impl.battle.prebattle_highlights.presenters.vehicle_markers_sub_presenter.IBattleSessionProvider.updateVehicleQuickShellChanger

- Kind: method
- Signature: (self, isActive)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.prebattle_highlights.presenters.vehicle_markers_sub_presenter.IBattleSessionProvider"
}

### gui.impl.battle.prebattle_highlights.presenters.vehicle_markers_sub_presenter.MARKER_X_FACTOR

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### gui.impl.battle.prebattle_highlights.presenters.vehicle_markers_sub_presenter.MARKER_Y_FACTOR

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.float"
}

### gui.impl.battle.prebattle_highlights.presenters.vehicle_markers_sub_presenter.PrebattleHighlightsMarkerModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 21, 
  "attribute_names": [
    "_initialize", 
    "getPersonal", 
    "getPosx", 
    "getPosy", 
    "getPrestigeEmblemType", 
    "getSquadIndex", 
    "getUserNameType", 
    "getVehId", 
    "getVehicleType", 
    "prestigeEmblem", 
    "setPersonal", 
    "setPosx", 
    "setPosy", 
    "setSquadIndex", 
    "setVehId", 
    "userName", 
    "vehicle"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

### gui.impl.battle.prebattle_highlights.presenters.vehicle_markers_sub_presenter.PrebattleHighlightsMarkerModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.prebattle_highlights.presenters.vehicle_markers_sub_presenter.PrebattleHighlightsMarkerModel"
}

### gui.impl.battle.prebattle_highlights.presenters.vehicle_markers_sub_presenter.PrebattleHighlightsMarkerModel.getPersonal

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.prebattle_highlights.presenters.vehicle_markers_sub_presenter.PrebattleHighlightsMarkerModel"
}

### gui.impl.battle.prebattle_highlights.presenters.vehicle_markers_sub_presenter.PrebattleHighlightsMarkerModel.getPosx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.prebattle_highlights.presenters.vehicle_markers_sub_presenter.PrebattleHighlightsMarkerModel"
}

### gui.impl.battle.prebattle_highlights.presenters.vehicle_markers_sub_presenter.PrebattleHighlightsMarkerModel.getPosy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.prebattle_highlights.presenters.vehicle_markers_sub_presenter.PrebattleHighlightsMarkerModel"
}

### gui.impl.battle.prebattle_highlights.presenters.vehicle_markers_sub_presenter.PrebattleHighlightsMarkerModel.getPrestigeEmblemType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.prebattle_highlights.presenters.vehicle_markers_sub_presenter.PrebattleHighlightsMarkerModel"
}

### gui.impl.battle.prebattle_highlights.presenters.vehicle_markers_sub_presenter.PrebattleHighlightsMarkerModel.getSquadIndex

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.prebattle_highlights.presenters.vehicle_markers_sub_presenter.PrebattleHighlightsMarkerModel"
}

### gui.impl.battle.prebattle_highlights.presenters.vehicle_markers_sub_presenter.PrebattleHighlightsMarkerModel.getUserNameType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.prebattle_highlights.presenters.vehicle_markers_sub_presenter.PrebattleHighlightsMarkerModel"
}

### gui.impl.battle.prebattle_highlights.presenters.vehicle_markers_sub_presenter.PrebattleHighlightsMarkerModel.getVehId

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.prebattle_highlights.presenters.vehicle_markers_sub_presenter.PrebattleHighlightsMarkerModel"
}

### gui.impl.battle.prebattle_highlights.presenters.vehicle_markers_sub_presenter.PrebattleHighlightsMarkerModel.getVehicleType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.prebattle_highlights.presenters.vehicle_markers_sub_presenter.PrebattleHighlightsMarkerModel"
}

### gui.impl.battle.prebattle_highlights.presenters.vehicle_markers_sub_presenter.PrebattleHighlightsMarkerModel.prestigeEmblem

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.battle.prebattle_highlights.presenters.vehicle_markers_sub_presenter.PrebattleHighlightsMarkerModel"
}

### gui.impl.battle.prebattle_highlights.presenters.vehicle_markers_sub_presenter.PrebattleHighlightsMarkerModel.setPersonal

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.prebattle_highlights.presenters.vehicle_markers_sub_presenter.PrebattleHighlightsMarkerModel"
}

### gui.impl.battle.prebattle_highlights.presenters.vehicle_markers_sub_presenter.PrebattleHighlightsMarkerModel.setPosx

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.prebattle_highlights.presenters.vehicle_markers_sub_presenter.PrebattleHighlightsMarkerModel"
}

### gui.impl.battle.prebattle_highlights.presenters.vehicle_markers_sub_presenter.PrebattleHighlightsMarkerModel.setPosy

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.prebattle_highlights.presenters.vehicle_markers_sub_presenter.PrebattleHighlightsMarkerModel"
}

### gui.impl.battle.prebattle_highlights.presenters.vehicle_markers_sub_presenter.PrebattleHighlightsMarkerModel.setSquadIndex

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.prebattle_highlights.presenters.vehicle_markers_sub_presenter.PrebattleHighlightsMarkerModel"
}

### gui.impl.battle.prebattle_highlights.presenters.vehicle_markers_sub_presenter.PrebattleHighlightsMarkerModel.setVehId

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.prebattle_highlights.presenters.vehicle_markers_sub_presenter.PrebattleHighlightsMarkerModel"
}

### gui.impl.battle.prebattle_highlights.presenters.vehicle_markers_sub_presenter.PrebattleHighlightsMarkerModel.userName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.battle.prebattle_highlights.presenters.vehicle_markers_sub_presenter.PrebattleHighlightsMarkerModel"
}

### gui.impl.battle.prebattle_highlights.presenters.vehicle_markers_sub_presenter.PrebattleHighlightsMarkerModel.vehicle

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.battle.prebattle_highlights.presenters.vehicle_markers_sub_presenter.PrebattleHighlightsMarkerModel"
}

### gui.impl.battle.prebattle_highlights.presenters.vehicle_markers_sub_presenter.SubModelPresenter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 20, 
  "attribute_names": [
    "_SubModelPresenter__isLoaded", 
    "_SubModelPresenter__parentView", 
    "_SubModelPresenter__viewModel", 
    "clear", 
    "createContextMenu", 
    "createContextMenuContent", 
    "createPopOver", 
    "createPopOverContent", 
    "createToolTip", 
    "createToolTipContent", 
    "finalize", 
    "getParentWindow", 
    "getViewModel", 
    "initialize", 
    "isLoaded", 
    "parentView"
  ], 
  "bases": [
    "helpers.events_handler.EventsHandler"
  ]
}

### gui.impl.battle.prebattle_highlights.presenters.vehicle_markers_sub_presenter.SubModelPresenter.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.prebattle_highlights.presenters.vehicle_markers_sub_presenter.SubModelPresenter"
}

### gui.impl.battle.prebattle_highlights.presenters.vehicle_markers_sub_presenter.SubModelPresenter.createContextMenu

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.prebattle_highlights.presenters.vehicle_markers_sub_presenter.SubModelPresenter"
}

### gui.impl.battle.prebattle_highlights.presenters.vehicle_markers_sub_presenter.SubModelPresenter.createContextMenuContent

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.prebattle_highlights.presenters.vehicle_markers_sub_presenter.SubModelPresenter"
}

### gui.impl.battle.prebattle_highlights.presenters.vehicle_markers_sub_presenter.SubModelPresenter.createPopOver

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.prebattle_highlights.presenters.vehicle_markers_sub_presenter.SubModelPresenter"
}

### gui.impl.battle.prebattle_highlights.presenters.vehicle_markers_sub_presenter.SubModelPresenter.createPopOverContent

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.prebattle_highlights.presenters.vehicle_markers_sub_presenter.SubModelPresenter"
}

### gui.impl.battle.prebattle_highlights.presenters.vehicle_markers_sub_presenter.SubModelPresenter.createToolTip

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.prebattle_highlights.presenters.vehicle_markers_sub_presenter.SubModelPresenter"
}

### gui.impl.battle.prebattle_highlights.presenters.vehicle_markers_sub_presenter.SubModelPresenter.createToolTipContent

- Kind: method
- Signature: (self, event, contentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.prebattle_highlights.presenters.vehicle_markers_sub_presenter.SubModelPresenter"
}

### gui.impl.battle.prebattle_highlights.presenters.vehicle_markers_sub_presenter.SubModelPresenter.finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.prebattle_highlights.presenters.vehicle_markers_sub_presenter.SubModelPresenter"
}

### gui.impl.battle.prebattle_highlights.presenters.vehicle_markers_sub_presenter.SubModelPresenter.getParentWindow

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.prebattle_highlights.presenters.vehicle_markers_sub_presenter.SubModelPresenter"
}

### gui.impl.battle.prebattle_highlights.presenters.vehicle_markers_sub_presenter.SubModelPresenter.getViewModel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.prebattle_highlights.presenters.vehicle_markers_sub_presenter.SubModelPresenter"
}

### gui.impl.battle.prebattle_highlights.presenters.vehicle_markers_sub_presenter.SubModelPresenter.initialize

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.prebattle_highlights.presenters.vehicle_markers_sub_presenter.SubModelPresenter"
}

### gui.impl.battle.prebattle_highlights.presenters.vehicle_markers_sub_presenter.SubModelPresenter.isLoaded

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.battle.prebattle_highlights.presenters.vehicle_markers_sub_presenter.SubModelPresenter"
}

### gui.impl.battle.prebattle_highlights.presenters.vehicle_markers_sub_presenter.SubModelPresenter.parentView

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.battle.prebattle_highlights.presenters.vehicle_markers_sub_presenter.SubModelPresenter"
}

### gui.impl.battle.prebattle_highlights.presenters.vehicle_markers_sub_presenter.VehicleMarkersSubPresenter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "_VehicleMarkersSubPresenter__initMarkers", 
    "_VehicleMarkersSubPresenter__sessionProvider", 
    "_VehicleMarkersSubPresenter__setPlayerInfo", 
    "_VehicleMarkersSubPresenter__setPrestigeInfo", 
    "_VehicleMarkersSubPresenter__setVehicleInfo", 
    "finalize", 
    "packModel"
  ], 
  "bases": [
    "frameworks.wulf.view.submodel_presenter.SubModelPresenter"
  ]
}

### gui.impl.battle.prebattle_highlights.presenters.vehicle_markers_sub_presenter.VehicleMarkersSubPresenter._VehicleMarkersSubPresenter__initMarkers

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.prebattle_highlights.presenters.vehicle_markers_sub_presenter.VehicleMarkersSubPresenter"
}

### gui.impl.battle.prebattle_highlights.presenters.vehicle_markers_sub_presenter.VehicleMarkersSubPresenter._VehicleMarkersSubPresenter__setPlayerInfo

- Kind: method
- Signature: (self, model, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.prebattle_highlights.presenters.vehicle_markers_sub_presenter.VehicleMarkersSubPresenter"
}

### gui.impl.battle.prebattle_highlights.presenters.vehicle_markers_sub_presenter.VehicleMarkersSubPresenter._VehicleMarkersSubPresenter__setPrestigeInfo

- Kind: method
- Signature: (self, model, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.prebattle_highlights.presenters.vehicle_markers_sub_presenter.VehicleMarkersSubPresenter"
}

### gui.impl.battle.prebattle_highlights.presenters.vehicle_markers_sub_presenter.VehicleMarkersSubPresenter._VehicleMarkersSubPresenter__setVehicleInfo

- Kind: method
- Signature: (self, model, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.prebattle_highlights.presenters.vehicle_markers_sub_presenter.VehicleMarkersSubPresenter"
}

### gui.impl.battle.prebattle_highlights.presenters.vehicle_markers_sub_presenter.VehicleMarkersSubPresenter.finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.prebattle_highlights.presenters.vehicle_markers_sub_presenter.VehicleMarkersSubPresenter"
}

### gui.impl.battle.prebattle_highlights.presenters.vehicle_markers_sub_presenter.VehicleMarkersSubPresenter.packModel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.prebattle_highlights.presenters.vehicle_markers_sub_presenter.VehicleMarkersSubPresenter"
}

### gui.impl.battle.prebattle_highlights.presenters.vehicle_markers_sub_presenter.WGMarkerPositionController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "add", 
    "clear", 
    "remove"
  ], 
  "bases": [
    "pybind11_builtins.pybind11_object"
  ]
}

### gui.impl.battle.prebattle_highlights.presenters.vehicle_markers_sub_presenter.WGMarkerPositionController.add

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

add(*args, **kwargs)
Overloaded function.

1. add(self: GUI.WGMarkerPositionController, arg0: BW::WULF::PyObjectViewModel, arg1: Vector3) -> None

2. add(self: GUI.WGMarkerPositionController, arg0: BW::WULF::PyObjectViewModel, arg1: Math.MatrixProvider) -> None

3. add(self: GUI.WGMarkerPositionController, arg0: BW::WULF::PyObjectViewModel, arg1: BW::ScaleformBW::WGVehicleMarkersMatrixProvider) -> None


Attributes JSON:
{
  "owner_class": "gui.impl.battle.prebattle_highlights.presenters.vehicle_markers_sub_presenter.WGMarkerPositionController"
}

### gui.impl.battle.prebattle_highlights.presenters.vehicle_markers_sub_presenter.WGMarkerPositionController.clear

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

clear(self: GUI.WGMarkerPositionController) -> None


Attributes JSON:
{
  "owner_class": "gui.impl.battle.prebattle_highlights.presenters.vehicle_markers_sub_presenter.WGMarkerPositionController"
}

### gui.impl.battle.prebattle_highlights.presenters.vehicle_markers_sub_presenter.WGMarkerPositionController.remove

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

remove(self: GUI.WGMarkerPositionController, arg0: BW::WULF::PyObjectViewModel) -> None


Attributes JSON:
{
  "owner_class": "gui.impl.battle.prebattle_highlights.presenters.vehicle_markers_sub_presenter.WGMarkerPositionController"
}

### gui.impl.battle.prebattle_highlights.presenters.vehicle_markers_sub_presenter.fillPrestigeEmblemModel

- Kind: function
- Signature: (model, level, vehCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.impl.battle.prebattle_highlights.presenters.vehicle_markers_sub_presenter.isPremium

- Kind: function
- Signature: (tags)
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

- gui.impl.battle.prebattle_highlights.presenters.vehicle_markers_sub_presenter.IBattleSessionProvider — DECLARES_METHOD → gui.impl.battle.prebattle_highlights.presenters.vehicle_markers_sub_presenter.IBattleSessionProvider.addArenaCtrl (Runtime class dictionary)
- gui.impl.battle.prebattle_highlights.presenters.vehicle_markers_sub_presenter.IBattleSessionProvider — DECLARES_METHOD → gui.impl.battle.prebattle_highlights.presenters.vehicle_markers_sub_presenter.IBattleSessionProvider.addHitDirection (Runtime class dictionary)
- gui.impl.battle.prebattle_highlights.presenters.vehicle_markers_sub_presenter.IBattleSessionProvider — DECLARES_METHOD → gui.impl.battle.prebattle_highlights.presenters.vehicle_markers_sub_presenter.IBattleSessionProvider.addViewComponent (Runtime class dictionary)
- gui.impl.battle.prebattle_highlights.presenters.vehicle_markers_sub_presenter.IBattleSessionProvider — DECLARES_METHOD → gui.impl.battle.prebattle_highlights.presenters.vehicle_markers_sub_presenter.IBattleSessionProvider.exit (Runtime class dictionary)
- gui.impl.battle.prebattle_highlights.presenters.vehicle_markers_sub_presenter.IBattleSessionProvider — DECLARES_METHOD → gui.impl.battle.prebattle_highlights.presenters.vehicle_markers_sub_presenter.IBattleSessionProvider.getArenaDP (Runtime class dictionary)
- gui.impl.battle.prebattle_highlights.presenters.vehicle_markers_sub_presenter.IBattleSessionProvider — DECLARES_METHOD → gui.impl.battle.prebattle_highlights.presenters.vehicle_markers_sub_presenter.IBattleSessionProvider.getCtx (Runtime class dictionary)
- gui.impl.battle.prebattle_highlights.presenters.vehicle_markers_sub_presenter.IBattleSessionProvider — DECLARES_METHOD → gui.impl.battle.prebattle_highlights.presenters.vehicle_markers_sub_presenter.IBattleSessionProvider.getExitResult (Runtime class dictionary)
- gui.impl.battle.prebattle_highlights.presenters.vehicle_markers_sub_presenter.IBattleSessionProvider — DECLARES_METHOD → gui.impl.battle.prebattle_highlights.presenters.vehicle_markers_sub_presenter.IBattleSessionProvider.handleContexChatCommand (Runtime class dictionary)
- gui.impl.battle.prebattle_highlights.presenters.vehicle_markers_sub_presenter.IBattleSessionProvider — DECLARES_METHOD → gui.impl.battle.prebattle_highlights.presenters.vehicle_markers_sub_presenter.IBattleSessionProvider.handleShortcutChatCommand (Runtime class dictionary)
- gui.impl.battle.prebattle_highlights.presenters.vehicle_markers_sub_presenter.IBattleSessionProvider — DECLARES_METHOD → gui.impl.battle.prebattle_highlights.presenters.vehicle_markers_sub_presenter.IBattleSessionProvider.invalidateVehicleState (Runtime class dictionary)
- gui.impl.battle.prebattle_highlights.presenters.vehicle_markers_sub_presenter.IBattleSessionProvider — DECLARES_METHOD → gui.impl.battle.prebattle_highlights.presenters.vehicle_markers_sub_presenter.IBattleSessionProvider.movingToRespawnBase (Runtime class dictionary)
- gui.impl.battle.prebattle_highlights.presenters.vehicle_markers_sub_presenter.IBattleSessionProvider — DECLARES_METHOD → gui.impl.battle.prebattle_highlights.presenters.vehicle_markers_sub_presenter.IBattleSessionProvider.registerViewComponents (Runtime class dictionary)
- gui.impl.battle.prebattle_highlights.presenters.vehicle_markers_sub_presenter.IBattleSessionProvider — DECLARES_METHOD → gui.impl.battle.prebattle_highlights.presenters.vehicle_markers_sub_presenter.IBattleSessionProvider.registerViewComponentsCtrl (Runtime class dictionary)
- gui.impl.battle.prebattle_highlights.presenters.vehicle_markers_sub_presenter.IBattleSessionProvider — DECLARES_METHOD → gui.impl.battle.prebattle_highlights.presenters.vehicle_markers_sub_presenter.IBattleSessionProvider.removeArenaCtrl (Runtime class dictionary)
- gui.impl.battle.prebattle_highlights.presenters.vehicle_markers_sub_presenter.IBattleSessionProvider — DECLARES_METHOD → gui.impl.battle.prebattle_highlights.presenters.vehicle_markers_sub_presenter.IBattleSessionProvider.removeViewComponent (Runtime class dictionary)
- gui.impl.battle.prebattle_highlights.presenters.vehicle_markers_sub_presenter.IBattleSessionProvider — DECLARES_METHOD → gui.impl.battle.prebattle_highlights.presenters.vehicle_markers_sub_presenter.IBattleSessionProvider.repairPointAction (Runtime class dictionary)
- gui.impl.battle.prebattle_highlights.presenters.vehicle_markers_sub_presenter.IBattleSessionProvider — DECLARES_METHOD → gui.impl.battle.prebattle_highlights.presenters.vehicle_markers_sub_presenter.IBattleSessionProvider.sendRequest (Runtime class dictionary)
- gui.impl.battle.prebattle_highlights.presenters.vehicle_markers_sub_presenter.IBattleSessionProvider — DECLARES_METHOD → gui.impl.battle.prebattle_highlights.presenters.vehicle_markers_sub_presenter.IBattleSessionProvider.setPlayerVehicle (Runtime class dictionary)
- gui.impl.battle.prebattle_highlights.presenters.vehicle_markers_sub_presenter.IBattleSessionProvider — DECLARES_METHOD → gui.impl.battle.prebattle_highlights.presenters.vehicle_markers_sub_presenter.IBattleSessionProvider.setVehicleHealth (Runtime class dictionary)
- gui.impl.battle.prebattle_highlights.presenters.vehicle_markers_sub_presenter.IBattleSessionProvider — DECLARES_METHOD → gui.impl.battle.prebattle_highlights.presenters.vehicle_markers_sub_presenter.IBattleSessionProvider.start (Runtime class dictionary)
- gui.impl.battle.prebattle_highlights.presenters.vehicle_markers_sub_presenter.IBattleSessionProvider — DECLARES_METHOD → gui.impl.battle.prebattle_highlights.presenters.vehicle_markers_sub_presenter.IBattleSessionProvider.startVehicleVisual (Runtime class dictionary)
- gui.impl.battle.prebattle_highlights.presenters.vehicle_markers_sub_presenter.IBattleSessionProvider — DECLARES_METHOD → gui.impl.battle.prebattle_highlights.presenters.vehicle_markers_sub_presenter.IBattleSessionProvider.stop (Runtime class dictionary)
- gui.impl.battle.prebattle_highlights.presenters.vehicle_markers_sub_presenter.IBattleSessionProvider — DECLARES_METHOD → gui.impl.battle.prebattle_highlights.presenters.vehicle_markers_sub_presenter.IBattleSessionProvider.stopVehicleVisual (Runtime class dictionary)
- gui.impl.battle.prebattle_highlights.presenters.vehicle_markers_sub_presenter.IBattleSessionProvider — DECLARES_METHOD → gui.impl.battle.prebattle_highlights.presenters.vehicle_markers_sub_presenter.IBattleSessionProvider.switchToPostmortem (Runtime class dictionary)
- gui.impl.battle.prebattle_highlights.presenters.vehicle_markers_sub_presenter.IBattleSessionProvider — DECLARES_METHOD → gui.impl.battle.prebattle_highlights.presenters.vehicle_markers_sub_presenter.IBattleSessionProvider.switchVehicle (Runtime class dictionary)
- gui.impl.battle.prebattle_highlights.presenters.vehicle_markers_sub_presenter.IBattleSessionProvider — DECLARES_METHOD → gui.impl.battle.prebattle_highlights.presenters.vehicle_markers_sub_presenter.IBattleSessionProvider.updateAvatarPrivateStats (Runtime class dictionary)
- gui.impl.battle.prebattle_highlights.presenters.vehicle_markers_sub_presenter.IBattleSessionProvider — DECLARES_METHOD → gui.impl.battle.prebattle_highlights.presenters.vehicle_markers_sub_presenter.IBattleSessionProvider.updateObservedVehicleData (Runtime class dictionary)
- gui.impl.battle.prebattle_highlights.presenters.vehicle_markers_sub_presenter.IBattleSessionProvider — DECLARES_METHOD → gui.impl.battle.prebattle_highlights.presenters.vehicle_markers_sub_presenter.IBattleSessionProvider.updateVehicleEffects (Runtime class dictionary)
- gui.impl.battle.prebattle_highlights.presenters.vehicle_markers_sub_presenter.IBattleSessionProvider — DECLARES_METHOD → gui.impl.battle.prebattle_highlights.presenters.vehicle_markers_sub_presenter.IBattleSessionProvider.updateVehicleQuickShellChanger (Runtime class dictionary)
- gui.impl.battle.prebattle_highlights.presenters.vehicle_markers_sub_presenter.IBattleSessionProvider — DECLARES_PROPERTY → gui.impl.battle.prebattle_highlights.presenters.vehicle_markers_sub_presenter.IBattleSessionProvider.arenaVisitor (Runtime property descriptor)
- gui.impl.battle.prebattle_highlights.presenters.vehicle_markers_sub_presenter.IBattleSessionProvider — DECLARES_PROPERTY → gui.impl.battle.prebattle_highlights.presenters.vehicle_markers_sub_presenter.IBattleSessionProvider.battleCache (Runtime property descriptor)
- gui.impl.battle.prebattle_highlights.presenters.vehicle_markers_sub_presenter.IBattleSessionProvider — DECLARES_PROPERTY → gui.impl.battle.prebattle_highlights.presenters.vehicle_markers_sub_presenter.IBattleSessionProvider.dynamic (Runtime property descriptor)
- gui.impl.battle.prebattle_highlights.presenters.vehicle_markers_sub_presenter.IBattleSessionProvider — DECLARES_PROPERTY → gui.impl.battle.prebattle_highlights.presenters.vehicle_markers_sub_presenter.IBattleSessionProvider.invitations (Runtime property descriptor)
- gui.impl.battle.prebattle_highlights.presenters.vehicle_markers_sub_presenter.IBattleSessionProvider — DECLARES_PROPERTY → gui.impl.battle.prebattle_highlights.presenters.vehicle_markers_sub_presenter.IBattleSessionProvider.isReplayPlaying (Runtime property descriptor)
- gui.impl.battle.prebattle_highlights.presenters.vehicle_markers_sub_presenter.IBattleSessionProvider — DECLARES_PROPERTY → gui.impl.battle.prebattle_highlights.presenters.vehicle_markers_sub_presenter.IBattleSessionProvider.shared (Runtime property descriptor)
- gui.impl.battle.prebattle_highlights.presenters.vehicle_markers_sub_presenter.IBattleSessionProvider — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.battle.prebattle_highlights.presenters.vehicle_markers_sub_presenter.PrebattleHighlightsMarkerModel — DECLARES_METHOD → gui.impl.battle.prebattle_highlights.presenters.vehicle_markers_sub_presenter.PrebattleHighlightsMarkerModel._initialize (Runtime class dictionary)
- gui.impl.battle.prebattle_highlights.presenters.vehicle_markers_sub_presenter.PrebattleHighlightsMarkerModel — DECLARES_METHOD → gui.impl.battle.prebattle_highlights.presenters.vehicle_markers_sub_presenter.PrebattleHighlightsMarkerModel.getPersonal (Runtime class dictionary)
- gui.impl.battle.prebattle_highlights.presenters.vehicle_markers_sub_presenter.PrebattleHighlightsMarkerModel — DECLARES_METHOD → gui.impl.battle.prebattle_highlights.presenters.vehicle_markers_sub_presenter.PrebattleHighlightsMarkerModel.getPosx (Runtime class dictionary)
- gui.impl.battle.prebattle_highlights.presenters.vehicle_markers_sub_presenter.PrebattleHighlightsMarkerModel — DECLARES_METHOD → gui.impl.battle.prebattle_highlights.presenters.vehicle_markers_sub_presenter.PrebattleHighlightsMarkerModel.getPosy (Runtime class dictionary)
- gui.impl.battle.prebattle_highlights.presenters.vehicle_markers_sub_presenter.PrebattleHighlightsMarkerModel — DECLARES_METHOD → gui.impl.battle.prebattle_highlights.presenters.vehicle_markers_sub_presenter.PrebattleHighlightsMarkerModel.getPrestigeEmblemType (Runtime class dictionary)
- gui.impl.battle.prebattle_highlights.presenters.vehicle_markers_sub_presenter.PrebattleHighlightsMarkerModel — DECLARES_METHOD → gui.impl.battle.prebattle_highlights.presenters.vehicle_markers_sub_presenter.PrebattleHighlightsMarkerModel.getSquadIndex (Runtime class dictionary)
- gui.impl.battle.prebattle_highlights.presenters.vehicle_markers_sub_presenter.PrebattleHighlightsMarkerModel — DECLARES_METHOD → gui.impl.battle.prebattle_highlights.presenters.vehicle_markers_sub_presenter.PrebattleHighlightsMarkerModel.getUserNameType (Runtime class dictionary)
- gui.impl.battle.prebattle_highlights.presenters.vehicle_markers_sub_presenter.PrebattleHighlightsMarkerModel — DECLARES_METHOD → gui.impl.battle.prebattle_highlights.presenters.vehicle_markers_sub_presenter.PrebattleHighlightsMarkerModel.getVehId (Runtime class dictionary)
- gui.impl.battle.prebattle_highlights.presenters.vehicle_markers_sub_presenter.PrebattleHighlightsMarkerModel — DECLARES_METHOD → gui.impl.battle.prebattle_highlights.presenters.vehicle_markers_sub_presenter.PrebattleHighlightsMarkerModel.getVehicleType (Runtime class dictionary)
- gui.impl.battle.prebattle_highlights.presenters.vehicle_markers_sub_presenter.PrebattleHighlightsMarkerModel — DECLARES_METHOD → gui.impl.battle.prebattle_highlights.presenters.vehicle_markers_sub_presenter.PrebattleHighlightsMarkerModel.setPersonal (Runtime class dictionary)
- gui.impl.battle.prebattle_highlights.presenters.vehicle_markers_sub_presenter.PrebattleHighlightsMarkerModel — DECLARES_METHOD → gui.impl.battle.prebattle_highlights.presenters.vehicle_markers_sub_presenter.PrebattleHighlightsMarkerModel.setPosx (Runtime class dictionary)
- gui.impl.battle.prebattle_highlights.presenters.vehicle_markers_sub_presenter.PrebattleHighlightsMarkerModel — DECLARES_METHOD → gui.impl.battle.prebattle_highlights.presenters.vehicle_markers_sub_presenter.PrebattleHighlightsMarkerModel.setPosy (Runtime class dictionary)
- gui.impl.battle.prebattle_highlights.presenters.vehicle_markers_sub_presenter.PrebattleHighlightsMarkerModel — DECLARES_METHOD → gui.impl.battle.prebattle_highlights.presenters.vehicle_markers_sub_presenter.PrebattleHighlightsMarkerModel.setSquadIndex (Runtime class dictionary)
- gui.impl.battle.prebattle_highlights.presenters.vehicle_markers_sub_presenter.PrebattleHighlightsMarkerModel — DECLARES_METHOD → gui.impl.battle.prebattle_highlights.presenters.vehicle_markers_sub_presenter.PrebattleHighlightsMarkerModel.setVehId (Runtime class dictionary)
- gui.impl.battle.prebattle_highlights.presenters.vehicle_markers_sub_presenter.PrebattleHighlightsMarkerModel — DECLARES_PROPERTY → gui.impl.battle.prebattle_highlights.presenters.vehicle_markers_sub_presenter.PrebattleHighlightsMarkerModel.prestigeEmblem (Runtime property descriptor)
- gui.impl.battle.prebattle_highlights.presenters.vehicle_markers_sub_presenter.PrebattleHighlightsMarkerModel — DECLARES_PROPERTY → gui.impl.battle.prebattle_highlights.presenters.vehicle_markers_sub_presenter.PrebattleHighlightsMarkerModel.userName (Runtime property descriptor)
- gui.impl.battle.prebattle_highlights.presenters.vehicle_markers_sub_presenter.PrebattleHighlightsMarkerModel — DECLARES_PROPERTY → gui.impl.battle.prebattle_highlights.presenters.vehicle_markers_sub_presenter.PrebattleHighlightsMarkerModel.vehicle (Runtime property descriptor)
- gui.impl.battle.prebattle_highlights.presenters.vehicle_markers_sub_presenter.PrebattleHighlightsMarkerModel — INHERITS → frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.battle.prebattle_highlights.presenters.vehicle_markers_sub_presenter.SubModelPresenter — DECLARES_METHOD → gui.impl.battle.prebattle_highlights.presenters.vehicle_markers_sub_presenter.SubModelPresenter.clear (Runtime class dictionary)
- gui.impl.battle.prebattle_highlights.presenters.vehicle_markers_sub_presenter.SubModelPresenter — DECLARES_METHOD → gui.impl.battle.prebattle_highlights.presenters.vehicle_markers_sub_presenter.SubModelPresenter.createContextMenu (Runtime class dictionary)
- gui.impl.battle.prebattle_highlights.presenters.vehicle_markers_sub_presenter.SubModelPresenter — DECLARES_METHOD → gui.impl.battle.prebattle_highlights.presenters.vehicle_markers_sub_presenter.SubModelPresenter.createContextMenuContent (Runtime class dictionary)
- gui.impl.battle.prebattle_highlights.presenters.vehicle_markers_sub_presenter.SubModelPresenter — DECLARES_METHOD → gui.impl.battle.prebattle_highlights.presenters.vehicle_markers_sub_presenter.SubModelPresenter.createPopOver (Runtime class dictionary)
- gui.impl.battle.prebattle_highlights.presenters.vehicle_markers_sub_presenter.SubModelPresenter — DECLARES_METHOD → gui.impl.battle.prebattle_highlights.presenters.vehicle_markers_sub_presenter.SubModelPresenter.createPopOverContent (Runtime class dictionary)
- gui.impl.battle.prebattle_highlights.presenters.vehicle_markers_sub_presenter.SubModelPresenter — DECLARES_METHOD → gui.impl.battle.prebattle_highlights.presenters.vehicle_markers_sub_presenter.SubModelPresenter.createToolTip (Runtime class dictionary)
- gui.impl.battle.prebattle_highlights.presenters.vehicle_markers_sub_presenter.SubModelPresenter — DECLARES_METHOD → gui.impl.battle.prebattle_highlights.presenters.vehicle_markers_sub_presenter.SubModelPresenter.createToolTipContent (Runtime class dictionary)
- gui.impl.battle.prebattle_highlights.presenters.vehicle_markers_sub_presenter.SubModelPresenter — DECLARES_METHOD → gui.impl.battle.prebattle_highlights.presenters.vehicle_markers_sub_presenter.SubModelPresenter.finalize (Runtime class dictionary)
- gui.impl.battle.prebattle_highlights.presenters.vehicle_markers_sub_presenter.SubModelPresenter — DECLARES_METHOD → gui.impl.battle.prebattle_highlights.presenters.vehicle_markers_sub_presenter.SubModelPresenter.getParentWindow (Runtime class dictionary)
- gui.impl.battle.prebattle_highlights.presenters.vehicle_markers_sub_presenter.SubModelPresenter — DECLARES_METHOD → gui.impl.battle.prebattle_highlights.presenters.vehicle_markers_sub_presenter.SubModelPresenter.getViewModel (Runtime class dictionary)
- gui.impl.battle.prebattle_highlights.presenters.vehicle_markers_sub_presenter.SubModelPresenter — DECLARES_METHOD → gui.impl.battle.prebattle_highlights.presenters.vehicle_markers_sub_presenter.SubModelPresenter.initialize (Runtime class dictionary)
- gui.impl.battle.prebattle_highlights.presenters.vehicle_markers_sub_presenter.SubModelPresenter — DECLARES_PROPERTY → gui.impl.battle.prebattle_highlights.presenters.vehicle_markers_sub_presenter.SubModelPresenter.isLoaded (Runtime property descriptor)
- gui.impl.battle.prebattle_highlights.presenters.vehicle_markers_sub_presenter.SubModelPresenter — DECLARES_PROPERTY → gui.impl.battle.prebattle_highlights.presenters.vehicle_markers_sub_presenter.SubModelPresenter.parentView (Runtime property descriptor)
- gui.impl.battle.prebattle_highlights.presenters.vehicle_markers_sub_presenter.SubModelPresenter — INHERITS → helpers.events_handler.EventsHandler (Runtime class __bases__)
- gui.impl.battle.prebattle_highlights.presenters.vehicle_markers_sub_presenter.VehicleMarkersSubPresenter — DECLARES_METHOD → gui.impl.battle.prebattle_highlights.presenters.vehicle_markers_sub_presenter.VehicleMarkersSubPresenter._VehicleMarkersSubPresenter__initMarkers (Runtime class dictionary)
- gui.impl.battle.prebattle_highlights.presenters.vehicle_markers_sub_presenter.VehicleMarkersSubPresenter — DECLARES_METHOD → gui.impl.battle.prebattle_highlights.presenters.vehicle_markers_sub_presenter.VehicleMarkersSubPresenter._VehicleMarkersSubPresenter__setPlayerInfo (Runtime class dictionary)
- gui.impl.battle.prebattle_highlights.presenters.vehicle_markers_sub_presenter.VehicleMarkersSubPresenter — DECLARES_METHOD → gui.impl.battle.prebattle_highlights.presenters.vehicle_markers_sub_presenter.VehicleMarkersSubPresenter._VehicleMarkersSubPresenter__setPrestigeInfo (Runtime class dictionary)
- gui.impl.battle.prebattle_highlights.presenters.vehicle_markers_sub_presenter.VehicleMarkersSubPresenter — DECLARES_METHOD → gui.impl.battle.prebattle_highlights.presenters.vehicle_markers_sub_presenter.VehicleMarkersSubPresenter._VehicleMarkersSubPresenter__setVehicleInfo (Runtime class dictionary)
- gui.impl.battle.prebattle_highlights.presenters.vehicle_markers_sub_presenter.VehicleMarkersSubPresenter — DECLARES_METHOD → gui.impl.battle.prebattle_highlights.presenters.vehicle_markers_sub_presenter.VehicleMarkersSubPresenter.finalize (Runtime class dictionary)
- gui.impl.battle.prebattle_highlights.presenters.vehicle_markers_sub_presenter.VehicleMarkersSubPresenter — DECLARES_METHOD → gui.impl.battle.prebattle_highlights.presenters.vehicle_markers_sub_presenter.VehicleMarkersSubPresenter.packModel (Runtime class dictionary)
- gui.impl.battle.prebattle_highlights.presenters.vehicle_markers_sub_presenter.VehicleMarkersSubPresenter — INHERITS → frameworks.wulf.view.submodel_presenter.SubModelPresenter (Runtime class __bases__)
- gui.impl.battle.prebattle_highlights.presenters.vehicle_markers_sub_presenter.WGMarkerPositionController — DECLARES_METHOD → gui.impl.battle.prebattle_highlights.presenters.vehicle_markers_sub_presenter.WGMarkerPositionController.add (Runtime class dictionary)
- gui.impl.battle.prebattle_highlights.presenters.vehicle_markers_sub_presenter.WGMarkerPositionController — DECLARES_METHOD → gui.impl.battle.prebattle_highlights.presenters.vehicle_markers_sub_presenter.WGMarkerPositionController.clear (Runtime class dictionary)
- gui.impl.battle.prebattle_highlights.presenters.vehicle_markers_sub_presenter.WGMarkerPositionController — DECLARES_METHOD → gui.impl.battle.prebattle_highlights.presenters.vehicle_markers_sub_presenter.WGMarkerPositionController.remove (Runtime class dictionary)
- gui.impl.battle.prebattle_highlights.presenters.vehicle_markers_sub_presenter.WGMarkerPositionController — INHERITS → pybind11_builtins.pybind11_object (Runtime class __bases__)
- gui.impl.battle.prebattle_highlights.presenters.vehicle_markers_sub_presenter — IMPORTS → BigWorld (Runtime module namespace reference)
- gui.impl.battle.prebattle_highlights.presenters.vehicle_markers_sub_presenter — IMPORTS → Math (Runtime module namespace reference)
- gui.impl.battle.prebattle_highlights.presenters.vehicle_markers_sub_presenter — IMPORTS → constants (Runtime module namespace reference)
- gui.impl.battle.prebattle_highlights.presenters.vehicle_markers_sub_presenter — IMPORTS → gui.battle_control.avatar_getter (Runtime module namespace reference)
- gui.impl.battle.prebattle_highlights.presenters.vehicle_markers_sub_presenter — IMPORTS → helpers.dependency (Runtime module namespace reference)
- gui.impl.battle.prebattle_highlights.presenters.vehicle_markers_sub_presenter — IMPORTS → items.vehicles (Runtime module namespace reference)
- gui.impl.battle.prebattle_highlights.presenters.vehicle_markers_sub_presenter — IMPORTS → nations (Runtime module namespace reference)
- gui.impl.battle.prebattle_highlights.presenters.vehicle_markers_sub_presenter — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-12T22:47:33Z | runtime_introspection | Read-only REPL inventory: 84 symbols and 87 relationships.
