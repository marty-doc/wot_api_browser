# gui.impl.battle.dog_tags.dog_tag_marker_view runtime API

- Module: gui.impl.battle.dog_tags.dog_tag_marker_view
- Status: runtime_inspected
- Last researched (UTC): 2026-12-12T22:47:32Z
- Symbols: 79
- Resources: 0

## Runtime symbols

### gui.impl.battle.dog_tags.dog_tag_marker_view

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 18, 
  "attribute_names": [
    "BigWorld", 
    "DisplayableDogTag", 
    "DogTagComposerInBattleGF", 
    "DogTagMarkerView", 
    "DogTagMarkerViewModel", 
    "IBattleSessionProvider", 
    "PlayerDogTag", 
    "R", 
    "ViewImpl", 
    "ViewSettings", 
    "absolute_import", 
    "dependency"
  ]
}

### gui.impl.battle.dog_tags.dog_tag_marker_view.DisplayableDogTag

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "fromDict", 
    "getClanTag", 
    "getComponentByType", 
    "getNickName"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.impl.battle.dog_tags.dog_tag_marker_view.DisplayableDogTag.fromDict

- Kind: method
- Signature: (dtDict)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.dog_tags.dog_tag_marker_view.DisplayableDogTag"
}

### gui.impl.battle.dog_tags.dog_tag_marker_view.DisplayableDogTag.getClanTag

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.dog_tags.dog_tag_marker_view.DisplayableDogTag"
}

### gui.impl.battle.dog_tags.dog_tag_marker_view.DisplayableDogTag.getComponentByType

- Kind: method
- Signature: (self, viewType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.dog_tags.dog_tag_marker_view.DisplayableDogTag"
}

### gui.impl.battle.dog_tags.dog_tag_marker_view.DisplayableDogTag.getNickName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.dog_tags.dog_tag_marker_view.DisplayableDogTag"
}

### gui.impl.battle.dog_tags.dog_tag_marker_view.DogTagComposerInBattleGF

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "fillModel"
  ], 
  "bases": [
    "gui.dog_tag_composer.DogTagComposerClient"
  ]
}

### gui.impl.battle.dog_tags.dog_tag_marker_view.DogTagComposerInBattleGF.fillModel

- Kind: method
- Signature: (self, model, dogTag)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.dog_tags.dog_tag_marker_view.DogTagComposerInBattleGF"
}

### gui.impl.battle.dog_tags.dog_tag_marker_view.DogTagMarkerView

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
  "attribute_names": [
    "_DogTagMarkerView__sessionProvider", 
    "_DogTagMarkerView__update", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_onLoading", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_impl.ViewImpl"
  ]
}

### gui.impl.battle.dog_tags.dog_tag_marker_view.DogTagMarkerView._DogTagMarkerView__update

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.dog_tags.dog_tag_marker_view.DogTagMarkerView"
}

### gui.impl.battle.dog_tags.dog_tag_marker_view.DogTagMarkerView._onLoading

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.dog_tags.dog_tag_marker_view.DogTagMarkerView"
}

### gui.impl.battle.dog_tags.dog_tag_marker_view.DogTagMarkerView.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.battle.dog_tags.dog_tag_marker_view.DogTagMarkerView"
}

### gui.impl.battle.dog_tags.dog_tag_marker_view.DogTagMarkerViewModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_initialize", 
    "getAnimation", 
    "setAnimation"
  ], 
  "bases": [
    "gui.impl.gen.view_models.views.lobby.dog_tags.dt_dog_tag.DtDogTag"
  ]
}

### gui.impl.battle.dog_tags.dog_tag_marker_view.DogTagMarkerViewModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.dog_tags.dog_tag_marker_view.DogTagMarkerViewModel"
}

### gui.impl.battle.dog_tags.dog_tag_marker_view.DogTagMarkerViewModel.getAnimation

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.dog_tags.dog_tag_marker_view.DogTagMarkerViewModel"
}

### gui.impl.battle.dog_tags.dog_tag_marker_view.DogTagMarkerViewModel.setAnimation

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.dog_tags.dog_tag_marker_view.DogTagMarkerViewModel"
}

### gui.impl.battle.dog_tags.dog_tag_marker_view.IBattleSessionProvider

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

### gui.impl.battle.dog_tags.dog_tag_marker_view.IBattleSessionProvider.addArenaCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.dog_tags.dog_tag_marker_view.IBattleSessionProvider"
}

### gui.impl.battle.dog_tags.dog_tag_marker_view.IBattleSessionProvider.addHitDirection

- Kind: method
- Signature: (self, hitDirYaw, attackerID, damage, isBlocked, critFlags, isHighExplosive, damagedID, attackReasonID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.dog_tags.dog_tag_marker_view.IBattleSessionProvider"
}

### gui.impl.battle.dog_tags.dog_tag_marker_view.IBattleSessionProvider.addViewComponent

- Kind: method
- Signature: (self, componentID, component, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.dog_tags.dog_tag_marker_view.IBattleSessionProvider"
}

### gui.impl.battle.dog_tags.dog_tag_marker_view.IBattleSessionProvider.arenaVisitor

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.battle.dog_tags.dog_tag_marker_view.IBattleSessionProvider"
}

### gui.impl.battle.dog_tags.dog_tag_marker_view.IBattleSessionProvider.battleCache

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.battle.dog_tags.dog_tag_marker_view.IBattleSessionProvider"
}

### gui.impl.battle.dog_tags.dog_tag_marker_view.IBattleSessionProvider.dynamic

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.battle.dog_tags.dog_tag_marker_view.IBattleSessionProvider"
}

### gui.impl.battle.dog_tags.dog_tag_marker_view.IBattleSessionProvider.exit

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.dog_tags.dog_tag_marker_view.IBattleSessionProvider"
}

### gui.impl.battle.dog_tags.dog_tag_marker_view.IBattleSessionProvider.getArenaDP

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.dog_tags.dog_tag_marker_view.IBattleSessionProvider"
}

### gui.impl.battle.dog_tags.dog_tag_marker_view.IBattleSessionProvider.getCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.dog_tags.dog_tag_marker_view.IBattleSessionProvider"
}

### gui.impl.battle.dog_tags.dog_tag_marker_view.IBattleSessionProvider.getExitResult

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.dog_tags.dog_tag_marker_view.IBattleSessionProvider"
}

### gui.impl.battle.dog_tags.dog_tag_marker_view.IBattleSessionProvider.handleContexChatCommand

- Kind: method
- Signature: (self, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.dog_tags.dog_tag_marker_view.IBattleSessionProvider"
}

### gui.impl.battle.dog_tags.dog_tag_marker_view.IBattleSessionProvider.handleShortcutChatCommand

- Kind: method
- Signature: (self, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.dog_tags.dog_tag_marker_view.IBattleSessionProvider"
}

### gui.impl.battle.dog_tags.dog_tag_marker_view.IBattleSessionProvider.invalidateVehicleState

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.dog_tags.dog_tag_marker_view.IBattleSessionProvider"
}

### gui.impl.battle.dog_tags.dog_tag_marker_view.IBattleSessionProvider.invitations

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.battle.dog_tags.dog_tag_marker_view.IBattleSessionProvider"
}

### gui.impl.battle.dog_tags.dog_tag_marker_view.IBattleSessionProvider.isReplayPlaying

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.battle.dog_tags.dog_tag_marker_view.IBattleSessionProvider"
}

### gui.impl.battle.dog_tags.dog_tag_marker_view.IBattleSessionProvider.movingToRespawnBase

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.dog_tags.dog_tag_marker_view.IBattleSessionProvider"
}

### gui.impl.battle.dog_tags.dog_tag_marker_view.IBattleSessionProvider.registerViewComponents

- Kind: method
- Signature: (self, *data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.dog_tags.dog_tag_marker_view.IBattleSessionProvider"
}

### gui.impl.battle.dog_tags.dog_tag_marker_view.IBattleSessionProvider.registerViewComponentsCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.dog_tags.dog_tag_marker_view.IBattleSessionProvider"
}

### gui.impl.battle.dog_tags.dog_tag_marker_view.IBattleSessionProvider.removeArenaCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.dog_tags.dog_tag_marker_view.IBattleSessionProvider"
}

### gui.impl.battle.dog_tags.dog_tag_marker_view.IBattleSessionProvider.removeViewComponent

- Kind: method
- Signature: (self, componentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.dog_tags.dog_tag_marker_view.IBattleSessionProvider"
}

### gui.impl.battle.dog_tags.dog_tag_marker_view.IBattleSessionProvider.repairPointAction

- Kind: method
- Signature: (self, repairPointIndex, action, nextActionTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.dog_tags.dog_tag_marker_view.IBattleSessionProvider"
}

### gui.impl.battle.dog_tags.dog_tag_marker_view.IBattleSessionProvider.sendRequest

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.dog_tags.dog_tag_marker_view.IBattleSessionProvider"
}

### gui.impl.battle.dog_tags.dog_tag_marker_view.IBattleSessionProvider.setPlayerVehicle

- Kind: method
- Signature: (self, vID, vDesc)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.dog_tags.dog_tag_marker_view.IBattleSessionProvider"
}

### gui.impl.battle.dog_tags.dog_tag_marker_view.IBattleSessionProvider.setVehicleHealth

- Kind: method
- Signature: (self, isPlayerVehicle, vehicleID, newHealth, attackerID, attackReasonID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.dog_tags.dog_tag_marker_view.IBattleSessionProvider"
}

### gui.impl.battle.dog_tags.dog_tag_marker_view.IBattleSessionProvider.shared

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.battle.dog_tags.dog_tag_marker_view.IBattleSessionProvider"
}

### gui.impl.battle.dog_tags.dog_tag_marker_view.IBattleSessionProvider.start

- Kind: method
- Signature: (self, setup)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.dog_tags.dog_tag_marker_view.IBattleSessionProvider"
}

### gui.impl.battle.dog_tags.dog_tag_marker_view.IBattleSessionProvider.startVehicleVisual

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.dog_tags.dog_tag_marker_view.IBattleSessionProvider"
}

### gui.impl.battle.dog_tags.dog_tag_marker_view.IBattleSessionProvider.stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.dog_tags.dog_tag_marker_view.IBattleSessionProvider"
}

### gui.impl.battle.dog_tags.dog_tag_marker_view.IBattleSessionProvider.stopVehicleVisual

- Kind: method
- Signature: (self, vehicleID, isPlayerVehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.dog_tags.dog_tag_marker_view.IBattleSessionProvider"
}

### gui.impl.battle.dog_tags.dog_tag_marker_view.IBattleSessionProvider.switchToPostmortem

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.dog_tags.dog_tag_marker_view.IBattleSessionProvider"
}

### gui.impl.battle.dog_tags.dog_tag_marker_view.IBattleSessionProvider.switchVehicle

- Kind: method
- Signature: (self, vehicleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.dog_tags.dog_tag_marker_view.IBattleSessionProvider"
}

### gui.impl.battle.dog_tags.dog_tag_marker_view.IBattleSessionProvider.updateAvatarPrivateStats

- Kind: method
- Signature: (self, stats)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.dog_tags.dog_tag_marker_view.IBattleSessionProvider"
}

### gui.impl.battle.dog_tags.dog_tag_marker_view.IBattleSessionProvider.updateObservedVehicleData

- Kind: method
- Signature: (self, vID, extraData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.dog_tags.dog_tag_marker_view.IBattleSessionProvider"
}

### gui.impl.battle.dog_tags.dog_tag_marker_view.IBattleSessionProvider.updateVehicleEffects

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.dog_tags.dog_tag_marker_view.IBattleSessionProvider"
}

### gui.impl.battle.dog_tags.dog_tag_marker_view.IBattleSessionProvider.updateVehicleQuickShellChanger

- Kind: method
- Signature: (self, isActive)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.dog_tags.dog_tag_marker_view.IBattleSessionProvider"
}

### gui.impl.battle.dog_tags.dog_tag_marker_view.PlayerDogTag

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "fromDict", 
    "getComponentByType", 
    "getComponentIter", 
    "toDict"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.impl.battle.dog_tags.dog_tag_marker_view.PlayerDogTag.fromDict

- Kind: method
- Signature: (dtDict)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.dog_tags.dog_tag_marker_view.PlayerDogTag"
}

### gui.impl.battle.dog_tags.dog_tag_marker_view.PlayerDogTag.getComponentByType

- Kind: method
- Signature: (self, viewType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.dog_tags.dog_tag_marker_view.PlayerDogTag"
}

### gui.impl.battle.dog_tags.dog_tag_marker_view.PlayerDogTag.getComponentIter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.dog_tags.dog_tag_marker_view.PlayerDogTag"
}

### gui.impl.battle.dog_tags.dog_tag_marker_view.PlayerDogTag.toDict

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.dog_tags.dog_tag_marker_view.PlayerDogTag"
}

### gui.impl.battle.dog_tags.dog_tag_marker_view.ViewImpl

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 23, 
  "attribute_names": [
    "_ViewImpl__createAdvancedTooltipContentWindow", 
    "_ViewImpl__createBackportPopOverContent", 
    "_ViewImpl__createSpecialTooltipContentWindow", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_finalize", 
    "_getPopOverLayer", 
    "_onLoading", 
    "createContextMenu", 
    "createContextMenuContent", 
    "createPopOver", 
    "createPopOverContent", 
    "createToolTip", 
    "createToolTipContent", 
    "gui", 
    "prepareBackportPopOverArgs", 
    "prepareBackportTooltipArgs"
  ], 
  "bases": [
    "frameworks.wulf.view.view.View", 
    "helpers.events_handler.EventsHandler", 
    "py2to3.patched_typing.Generic"
  ]
}

### gui.impl.battle.dog_tags.dog_tag_marker_view.ViewImpl._ViewImpl__createAdvancedTooltipContentWindow

- Kind: method
- Signature: (self, event, parentWindow)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.dog_tags.dog_tag_marker_view.ViewImpl"
}

### gui.impl.battle.dog_tags.dog_tag_marker_view.ViewImpl._ViewImpl__createBackportPopOverContent

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.dog_tags.dog_tag_marker_view.ViewImpl"
}

### gui.impl.battle.dog_tags.dog_tag_marker_view.ViewImpl._ViewImpl__createSpecialTooltipContentWindow

- Kind: method
- Signature: (self, event, parentWindow)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.dog_tags.dog_tag_marker_view.ViewImpl"
}

### gui.impl.battle.dog_tags.dog_tag_marker_view.ViewImpl._finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.dog_tags.dog_tag_marker_view.ViewImpl"
}

### gui.impl.battle.dog_tags.dog_tag_marker_view.ViewImpl._getPopOverLayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.dog_tags.dog_tag_marker_view.ViewImpl"
}

### gui.impl.battle.dog_tags.dog_tag_marker_view.ViewImpl._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.dog_tags.dog_tag_marker_view.ViewImpl"
}

### gui.impl.battle.dog_tags.dog_tag_marker_view.ViewImpl.createContextMenu

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.dog_tags.dog_tag_marker_view.ViewImpl"
}

### gui.impl.battle.dog_tags.dog_tag_marker_view.ViewImpl.createContextMenuContent

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.dog_tags.dog_tag_marker_view.ViewImpl"
}

### gui.impl.battle.dog_tags.dog_tag_marker_view.ViewImpl.createPopOver

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.dog_tags.dog_tag_marker_view.ViewImpl"
}

### gui.impl.battle.dog_tags.dog_tag_marker_view.ViewImpl.createPopOverContent

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.dog_tags.dog_tag_marker_view.ViewImpl"
}

### gui.impl.battle.dog_tags.dog_tag_marker_view.ViewImpl.createToolTip

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.dog_tags.dog_tag_marker_view.ViewImpl"
}

### gui.impl.battle.dog_tags.dog_tag_marker_view.ViewImpl.createToolTipContent

- Kind: method
- Signature: (self, event, contentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.dog_tags.dog_tag_marker_view.ViewImpl"
}

### gui.impl.battle.dog_tags.dog_tag_marker_view.ViewImpl.prepareBackportPopOverArgs

- Kind: method
- Signature: (self, args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.dog_tags.dog_tag_marker_view.ViewImpl"
}

### gui.impl.battle.dog_tags.dog_tag_marker_view.ViewImpl.prepareBackportTooltipArgs

- Kind: method
- Signature: (self, args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.dog_tags.dog_tag_marker_view.ViewImpl"
}

### gui.impl.battle.dog_tags.dog_tag_marker_view.ViewSettings

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 18, 
  "attribute_names": [
    "_ViewSettings__proxy", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "args", 
    "clear", 
    "flags", 
    "kwargs", 
    "layoutID", 
    "model", 
    "proxy", 
    "sharedLayoutID"
  ], 
  "bases": [
    "py2to3.patched_typing.Generic"
  ]
}

### gui.impl.battle.dog_tags.dog_tag_marker_view.ViewSettings.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.dog_tags.dog_tag_marker_view.ViewSettings"
}

### gui.impl.battle.dog_tags.dog_tag_marker_view.ViewSettings.flags

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.battle.dog_tags.dog_tag_marker_view.ViewSettings"
}

### gui.impl.battle.dog_tags.dog_tag_marker_view.ViewSettings.layoutID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.battle.dog_tags.dog_tag_marker_view.ViewSettings"
}

### gui.impl.battle.dog_tags.dog_tag_marker_view.ViewSettings.model

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.battle.dog_tags.dog_tag_marker_view.ViewSettings"
}

### gui.impl.battle.dog_tags.dog_tag_marker_view.ViewSettings.proxy

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.battle.dog_tags.dog_tag_marker_view.ViewSettings"
}

### gui.impl.battle.dog_tags.dog_tag_marker_view.ViewSettings.sharedLayoutID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.battle.dog_tags.dog_tag_marker_view.ViewSettings"
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- gui.impl.battle.dog_tags.dog_tag_marker_view.DisplayableDogTag — DECLARES_METHOD → gui.impl.battle.dog_tags.dog_tag_marker_view.DisplayableDogTag.fromDict (Runtime class dictionary)
- gui.impl.battle.dog_tags.dog_tag_marker_view.DisplayableDogTag — DECLARES_METHOD → gui.impl.battle.dog_tags.dog_tag_marker_view.DisplayableDogTag.getClanTag (Runtime class dictionary)
- gui.impl.battle.dog_tags.dog_tag_marker_view.DisplayableDogTag — DECLARES_METHOD → gui.impl.battle.dog_tags.dog_tag_marker_view.DisplayableDogTag.getComponentByType (Runtime class dictionary)
- gui.impl.battle.dog_tags.dog_tag_marker_view.DisplayableDogTag — DECLARES_METHOD → gui.impl.battle.dog_tags.dog_tag_marker_view.DisplayableDogTag.getNickName (Runtime class dictionary)
- gui.impl.battle.dog_tags.dog_tag_marker_view.DisplayableDogTag — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.battle.dog_tags.dog_tag_marker_view.DogTagComposerInBattleGF — DECLARES_METHOD → gui.impl.battle.dog_tags.dog_tag_marker_view.DogTagComposerInBattleGF.fillModel (Runtime class dictionary)
- gui.impl.battle.dog_tags.dog_tag_marker_view.DogTagComposerInBattleGF — INHERITS → gui.dog_tag_composer.DogTagComposerClient (Runtime class __bases__)
- gui.impl.battle.dog_tags.dog_tag_marker_view.DogTagMarkerViewModel — DECLARES_METHOD → gui.impl.battle.dog_tags.dog_tag_marker_view.DogTagMarkerViewModel._initialize (Runtime class dictionary)
- gui.impl.battle.dog_tags.dog_tag_marker_view.DogTagMarkerViewModel — DECLARES_METHOD → gui.impl.battle.dog_tags.dog_tag_marker_view.DogTagMarkerViewModel.getAnimation (Runtime class dictionary)
- gui.impl.battle.dog_tags.dog_tag_marker_view.DogTagMarkerViewModel — DECLARES_METHOD → gui.impl.battle.dog_tags.dog_tag_marker_view.DogTagMarkerViewModel.setAnimation (Runtime class dictionary)
- gui.impl.battle.dog_tags.dog_tag_marker_view.DogTagMarkerViewModel — INHERITS → gui.impl.gen.view_models.views.lobby.dog_tags.dt_dog_tag.DtDogTag (Runtime class __bases__)
- gui.impl.battle.dog_tags.dog_tag_marker_view.DogTagMarkerView — DECLARES_METHOD → gui.impl.battle.dog_tags.dog_tag_marker_view.DogTagMarkerView._DogTagMarkerView__update (Runtime class dictionary)
- gui.impl.battle.dog_tags.dog_tag_marker_view.DogTagMarkerView — DECLARES_METHOD → gui.impl.battle.dog_tags.dog_tag_marker_view.DogTagMarkerView._onLoading (Runtime class dictionary)
- gui.impl.battle.dog_tags.dog_tag_marker_view.DogTagMarkerView — DECLARES_PROPERTY → gui.impl.battle.dog_tags.dog_tag_marker_view.DogTagMarkerView.viewModel (Runtime property descriptor)
- gui.impl.battle.dog_tags.dog_tag_marker_view.DogTagMarkerView — INHERITS → gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- gui.impl.battle.dog_tags.dog_tag_marker_view.IBattleSessionProvider — DECLARES_METHOD → gui.impl.battle.dog_tags.dog_tag_marker_view.IBattleSessionProvider.addArenaCtrl (Runtime class dictionary)
- gui.impl.battle.dog_tags.dog_tag_marker_view.IBattleSessionProvider — DECLARES_METHOD → gui.impl.battle.dog_tags.dog_tag_marker_view.IBattleSessionProvider.addHitDirection (Runtime class dictionary)
- gui.impl.battle.dog_tags.dog_tag_marker_view.IBattleSessionProvider — DECLARES_METHOD → gui.impl.battle.dog_tags.dog_tag_marker_view.IBattleSessionProvider.addViewComponent (Runtime class dictionary)
- gui.impl.battle.dog_tags.dog_tag_marker_view.IBattleSessionProvider — DECLARES_METHOD → gui.impl.battle.dog_tags.dog_tag_marker_view.IBattleSessionProvider.exit (Runtime class dictionary)
- gui.impl.battle.dog_tags.dog_tag_marker_view.IBattleSessionProvider — DECLARES_METHOD → gui.impl.battle.dog_tags.dog_tag_marker_view.IBattleSessionProvider.getArenaDP (Runtime class dictionary)
- gui.impl.battle.dog_tags.dog_tag_marker_view.IBattleSessionProvider — DECLARES_METHOD → gui.impl.battle.dog_tags.dog_tag_marker_view.IBattleSessionProvider.getCtx (Runtime class dictionary)
- gui.impl.battle.dog_tags.dog_tag_marker_view.IBattleSessionProvider — DECLARES_METHOD → gui.impl.battle.dog_tags.dog_tag_marker_view.IBattleSessionProvider.getExitResult (Runtime class dictionary)
- gui.impl.battle.dog_tags.dog_tag_marker_view.IBattleSessionProvider — DECLARES_METHOD → gui.impl.battle.dog_tags.dog_tag_marker_view.IBattleSessionProvider.handleContexChatCommand (Runtime class dictionary)
- gui.impl.battle.dog_tags.dog_tag_marker_view.IBattleSessionProvider — DECLARES_METHOD → gui.impl.battle.dog_tags.dog_tag_marker_view.IBattleSessionProvider.handleShortcutChatCommand (Runtime class dictionary)
- gui.impl.battle.dog_tags.dog_tag_marker_view.IBattleSessionProvider — DECLARES_METHOD → gui.impl.battle.dog_tags.dog_tag_marker_view.IBattleSessionProvider.invalidateVehicleState (Runtime class dictionary)
- gui.impl.battle.dog_tags.dog_tag_marker_view.IBattleSessionProvider — DECLARES_METHOD → gui.impl.battle.dog_tags.dog_tag_marker_view.IBattleSessionProvider.movingToRespawnBase (Runtime class dictionary)
- gui.impl.battle.dog_tags.dog_tag_marker_view.IBattleSessionProvider — DECLARES_METHOD → gui.impl.battle.dog_tags.dog_tag_marker_view.IBattleSessionProvider.registerViewComponents (Runtime class dictionary)
- gui.impl.battle.dog_tags.dog_tag_marker_view.IBattleSessionProvider — DECLARES_METHOD → gui.impl.battle.dog_tags.dog_tag_marker_view.IBattleSessionProvider.registerViewComponentsCtrl (Runtime class dictionary)
- gui.impl.battle.dog_tags.dog_tag_marker_view.IBattleSessionProvider — DECLARES_METHOD → gui.impl.battle.dog_tags.dog_tag_marker_view.IBattleSessionProvider.removeArenaCtrl (Runtime class dictionary)
- gui.impl.battle.dog_tags.dog_tag_marker_view.IBattleSessionProvider — DECLARES_METHOD → gui.impl.battle.dog_tags.dog_tag_marker_view.IBattleSessionProvider.removeViewComponent (Runtime class dictionary)
- gui.impl.battle.dog_tags.dog_tag_marker_view.IBattleSessionProvider — DECLARES_METHOD → gui.impl.battle.dog_tags.dog_tag_marker_view.IBattleSessionProvider.repairPointAction (Runtime class dictionary)
- gui.impl.battle.dog_tags.dog_tag_marker_view.IBattleSessionProvider — DECLARES_METHOD → gui.impl.battle.dog_tags.dog_tag_marker_view.IBattleSessionProvider.sendRequest (Runtime class dictionary)
- gui.impl.battle.dog_tags.dog_tag_marker_view.IBattleSessionProvider — DECLARES_METHOD → gui.impl.battle.dog_tags.dog_tag_marker_view.IBattleSessionProvider.setPlayerVehicle (Runtime class dictionary)
- gui.impl.battle.dog_tags.dog_tag_marker_view.IBattleSessionProvider — DECLARES_METHOD → gui.impl.battle.dog_tags.dog_tag_marker_view.IBattleSessionProvider.setVehicleHealth (Runtime class dictionary)
- gui.impl.battle.dog_tags.dog_tag_marker_view.IBattleSessionProvider — DECLARES_METHOD → gui.impl.battle.dog_tags.dog_tag_marker_view.IBattleSessionProvider.start (Runtime class dictionary)
- gui.impl.battle.dog_tags.dog_tag_marker_view.IBattleSessionProvider — DECLARES_METHOD → gui.impl.battle.dog_tags.dog_tag_marker_view.IBattleSessionProvider.startVehicleVisual (Runtime class dictionary)
- gui.impl.battle.dog_tags.dog_tag_marker_view.IBattleSessionProvider — DECLARES_METHOD → gui.impl.battle.dog_tags.dog_tag_marker_view.IBattleSessionProvider.stop (Runtime class dictionary)
- gui.impl.battle.dog_tags.dog_tag_marker_view.IBattleSessionProvider — DECLARES_METHOD → gui.impl.battle.dog_tags.dog_tag_marker_view.IBattleSessionProvider.stopVehicleVisual (Runtime class dictionary)
- gui.impl.battle.dog_tags.dog_tag_marker_view.IBattleSessionProvider — DECLARES_METHOD → gui.impl.battle.dog_tags.dog_tag_marker_view.IBattleSessionProvider.switchToPostmortem (Runtime class dictionary)
- gui.impl.battle.dog_tags.dog_tag_marker_view.IBattleSessionProvider — DECLARES_METHOD → gui.impl.battle.dog_tags.dog_tag_marker_view.IBattleSessionProvider.switchVehicle (Runtime class dictionary)
- gui.impl.battle.dog_tags.dog_tag_marker_view.IBattleSessionProvider — DECLARES_METHOD → gui.impl.battle.dog_tags.dog_tag_marker_view.IBattleSessionProvider.updateAvatarPrivateStats (Runtime class dictionary)
- gui.impl.battle.dog_tags.dog_tag_marker_view.IBattleSessionProvider — DECLARES_METHOD → gui.impl.battle.dog_tags.dog_tag_marker_view.IBattleSessionProvider.updateObservedVehicleData (Runtime class dictionary)
- gui.impl.battle.dog_tags.dog_tag_marker_view.IBattleSessionProvider — DECLARES_METHOD → gui.impl.battle.dog_tags.dog_tag_marker_view.IBattleSessionProvider.updateVehicleEffects (Runtime class dictionary)
- gui.impl.battle.dog_tags.dog_tag_marker_view.IBattleSessionProvider — DECLARES_METHOD → gui.impl.battle.dog_tags.dog_tag_marker_view.IBattleSessionProvider.updateVehicleQuickShellChanger (Runtime class dictionary)
- gui.impl.battle.dog_tags.dog_tag_marker_view.IBattleSessionProvider — DECLARES_PROPERTY → gui.impl.battle.dog_tags.dog_tag_marker_view.IBattleSessionProvider.arenaVisitor (Runtime property descriptor)
- gui.impl.battle.dog_tags.dog_tag_marker_view.IBattleSessionProvider — DECLARES_PROPERTY → gui.impl.battle.dog_tags.dog_tag_marker_view.IBattleSessionProvider.battleCache (Runtime property descriptor)
- gui.impl.battle.dog_tags.dog_tag_marker_view.IBattleSessionProvider — DECLARES_PROPERTY → gui.impl.battle.dog_tags.dog_tag_marker_view.IBattleSessionProvider.dynamic (Runtime property descriptor)
- gui.impl.battle.dog_tags.dog_tag_marker_view.IBattleSessionProvider — DECLARES_PROPERTY → gui.impl.battle.dog_tags.dog_tag_marker_view.IBattleSessionProvider.invitations (Runtime property descriptor)
- gui.impl.battle.dog_tags.dog_tag_marker_view.IBattleSessionProvider — DECLARES_PROPERTY → gui.impl.battle.dog_tags.dog_tag_marker_view.IBattleSessionProvider.isReplayPlaying (Runtime property descriptor)
- gui.impl.battle.dog_tags.dog_tag_marker_view.IBattleSessionProvider — DECLARES_PROPERTY → gui.impl.battle.dog_tags.dog_tag_marker_view.IBattleSessionProvider.shared (Runtime property descriptor)
- gui.impl.battle.dog_tags.dog_tag_marker_view.IBattleSessionProvider — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.battle.dog_tags.dog_tag_marker_view.PlayerDogTag — DECLARES_METHOD → gui.impl.battle.dog_tags.dog_tag_marker_view.PlayerDogTag.fromDict (Runtime class dictionary)
- gui.impl.battle.dog_tags.dog_tag_marker_view.PlayerDogTag — DECLARES_METHOD → gui.impl.battle.dog_tags.dog_tag_marker_view.PlayerDogTag.getComponentByType (Runtime class dictionary)
- gui.impl.battle.dog_tags.dog_tag_marker_view.PlayerDogTag — DECLARES_METHOD → gui.impl.battle.dog_tags.dog_tag_marker_view.PlayerDogTag.getComponentIter (Runtime class dictionary)
- gui.impl.battle.dog_tags.dog_tag_marker_view.PlayerDogTag — DECLARES_METHOD → gui.impl.battle.dog_tags.dog_tag_marker_view.PlayerDogTag.toDict (Runtime class dictionary)
- gui.impl.battle.dog_tags.dog_tag_marker_view.PlayerDogTag — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.battle.dog_tags.dog_tag_marker_view.ViewImpl — DECLARES_METHOD → gui.impl.battle.dog_tags.dog_tag_marker_view.ViewImpl._ViewImpl__createAdvancedTooltipContentWindow (Runtime class dictionary)
- gui.impl.battle.dog_tags.dog_tag_marker_view.ViewImpl — DECLARES_METHOD → gui.impl.battle.dog_tags.dog_tag_marker_view.ViewImpl._ViewImpl__createBackportPopOverContent (Runtime class dictionary)
- gui.impl.battle.dog_tags.dog_tag_marker_view.ViewImpl — DECLARES_METHOD → gui.impl.battle.dog_tags.dog_tag_marker_view.ViewImpl._ViewImpl__createSpecialTooltipContentWindow (Runtime class dictionary)
- gui.impl.battle.dog_tags.dog_tag_marker_view.ViewImpl — DECLARES_METHOD → gui.impl.battle.dog_tags.dog_tag_marker_view.ViewImpl._finalize (Runtime class dictionary)
- gui.impl.battle.dog_tags.dog_tag_marker_view.ViewImpl — DECLARES_METHOD → gui.impl.battle.dog_tags.dog_tag_marker_view.ViewImpl._getPopOverLayer (Runtime class dictionary)
- gui.impl.battle.dog_tags.dog_tag_marker_view.ViewImpl — DECLARES_METHOD → gui.impl.battle.dog_tags.dog_tag_marker_view.ViewImpl._onLoading (Runtime class dictionary)
- gui.impl.battle.dog_tags.dog_tag_marker_view.ViewImpl — DECLARES_METHOD → gui.impl.battle.dog_tags.dog_tag_marker_view.ViewImpl.createContextMenu (Runtime class dictionary)
- gui.impl.battle.dog_tags.dog_tag_marker_view.ViewImpl — DECLARES_METHOD → gui.impl.battle.dog_tags.dog_tag_marker_view.ViewImpl.createContextMenuContent (Runtime class dictionary)
- gui.impl.battle.dog_tags.dog_tag_marker_view.ViewImpl — DECLARES_METHOD → gui.impl.battle.dog_tags.dog_tag_marker_view.ViewImpl.createPopOver (Runtime class dictionary)
- gui.impl.battle.dog_tags.dog_tag_marker_view.ViewImpl — DECLARES_METHOD → gui.impl.battle.dog_tags.dog_tag_marker_view.ViewImpl.createPopOverContent (Runtime class dictionary)
- gui.impl.battle.dog_tags.dog_tag_marker_view.ViewImpl — DECLARES_METHOD → gui.impl.battle.dog_tags.dog_tag_marker_view.ViewImpl.createToolTip (Runtime class dictionary)
- gui.impl.battle.dog_tags.dog_tag_marker_view.ViewImpl — DECLARES_METHOD → gui.impl.battle.dog_tags.dog_tag_marker_view.ViewImpl.createToolTipContent (Runtime class dictionary)
- gui.impl.battle.dog_tags.dog_tag_marker_view.ViewImpl — DECLARES_METHOD → gui.impl.battle.dog_tags.dog_tag_marker_view.ViewImpl.prepareBackportPopOverArgs (Runtime class dictionary)
- gui.impl.battle.dog_tags.dog_tag_marker_view.ViewImpl — DECLARES_METHOD → gui.impl.battle.dog_tags.dog_tag_marker_view.ViewImpl.prepareBackportTooltipArgs (Runtime class dictionary)
- gui.impl.battle.dog_tags.dog_tag_marker_view.ViewImpl — INHERITS → frameworks.wulf.view.view.View (Runtime class __bases__)
- gui.impl.battle.dog_tags.dog_tag_marker_view.ViewImpl — INHERITS → helpers.events_handler.EventsHandler (Runtime class __bases__)
- gui.impl.battle.dog_tags.dog_tag_marker_view.ViewImpl — INHERITS → py2to3.patched_typing.Generic (Runtime class __bases__)
- gui.impl.battle.dog_tags.dog_tag_marker_view.ViewSettings — DECLARES_METHOD → gui.impl.battle.dog_tags.dog_tag_marker_view.ViewSettings.clear (Runtime class dictionary)
- gui.impl.battle.dog_tags.dog_tag_marker_view.ViewSettings — DECLARES_PROPERTY → gui.impl.battle.dog_tags.dog_tag_marker_view.ViewSettings.flags (Runtime property descriptor)
- gui.impl.battle.dog_tags.dog_tag_marker_view.ViewSettings — DECLARES_PROPERTY → gui.impl.battle.dog_tags.dog_tag_marker_view.ViewSettings.layoutID (Runtime property descriptor)
- gui.impl.battle.dog_tags.dog_tag_marker_view.ViewSettings — DECLARES_PROPERTY → gui.impl.battle.dog_tags.dog_tag_marker_view.ViewSettings.model (Runtime property descriptor)
- gui.impl.battle.dog_tags.dog_tag_marker_view.ViewSettings — DECLARES_PROPERTY → gui.impl.battle.dog_tags.dog_tag_marker_view.ViewSettings.proxy (Runtime property descriptor)
- gui.impl.battle.dog_tags.dog_tag_marker_view.ViewSettings — DECLARES_PROPERTY → gui.impl.battle.dog_tags.dog_tag_marker_view.ViewSettings.sharedLayoutID (Runtime property descriptor)
- gui.impl.battle.dog_tags.dog_tag_marker_view.ViewSettings — INHERITS → py2to3.patched_typing.Generic (Runtime class __bases__)
- gui.impl.battle.dog_tags.dog_tag_marker_view — IMPORTS → BigWorld (Runtime module namespace reference)
- gui.impl.battle.dog_tags.dog_tag_marker_view — IMPORTS → helpers.dependency (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-12T22:47:32Z | runtime_introspection | Read-only REPL inventory: 79 symbols and 82 relationships.
