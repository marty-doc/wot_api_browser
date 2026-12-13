# gui.game_control.maps_training_controller runtime API

- Module: gui.game_control.maps_training_controller
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:20:05Z
- Symbols: 217
- Resources: 0

## Runtime symbols

### gui.game_control.maps_training_controller

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 42, 
  "attribute_names": [
    "ArenaType", 
    "BigWorld", 
    "CallbackDataNames", 
    "EVENT_BUS_SCOPE", 
    "Event", 
    "FUNCTIONAL_FLAG", 
    "IBattleSessionProvider", 
    "ICustomizationService", 
    "IGlobalListener", 
    "IItemsCache", 
    "ILobbyContext", 
    "IMapsTrainingController", 
    "LOG_ERROR", 
    "MapsTrainingClientSettings", 
    "MapsTrainingController", 
    "MapsTrainingSound", 
    "PREBATTLE_ACTION_NAME", 
    "PrbAction", 
    "REQUEST_COOLDOWN", 
    "absolute_import", 
    "adisp", 
    "condition", 
    "dependency", 
    "event_dispatcher", 
    "events", 
    "g_currentPreviewVehicle", 
    "g_eventBus", 
    "g_replayCtrl", 
    "getVehicleClass", 
    "isCodeValid", 
    "isPlayerAccount", 
    "partial", 
    "typing", 
    "unpackMapsTrainingRewards", 
    "unpackMapsTrainingScenarios", 
    "vehicles"
  ]
}

### gui.game_control.maps_training_controller.CallbackDataNames

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 22, 
  "attribute_names": [
    "APPLY_ZOOM", 
    "BW_CHAT2_REPLAY_ACTION_RECEIVED_CALLBACK", 
    "CLIENT_VEHICLE_STATE_GROUP", 
    "DYN_SQUAD_ACCEPT_ACTION_NAME", 
    "DYN_SQUAD_REJECT_ACTION_NAME", 
    "DYN_SQUAD_SEND_ACTION_NAME", 
    "GUN_DAMAGE_SOUND", 
    "HIDE_AUTO_AIM_MARKER", 
    "HIDE_BATTLE_HINT", 
    "HINT_CLOSE", 
    "HINT_COMPLETE", 
    "HINT_HIDE", 
    "HINT_ONHIDED", 
    "HINT_SHOW", 
    "MT_CONFIG_CALLBACK", 
    "ON_TARGET_VEHICLE_CHANGED", 
    "SHOW_AUTO_AIM_MARKER", 
    "SHOW_BATTLE_HINT"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.game_control.maps_training_controller.EVENT_BUS_SCOPE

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

### gui.game_control.maps_training_controller.FUNCTIONAL_FLAG

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 41, 
  "attribute_names": [
    "BATTLE_ROYALE", 
    "BATTLE_SESSION", 
    "COMP7", 
    "COMP7_LIGHT", 
    "DEFAULT", 
    "EPIC", 
    "EPIC_TRAINING", 
    "EVENT", 
    "EXIT", 
    "E_SPORT", 
    "FUN_RANDOM", 
    "GRINCH", 
    "LAST_STAND", 
    "LEGACY", 
    "LEGACY_BITMASK", 
    "LEGACY_INIT", 
    "LEGACY_INTRO", 
    "LOAD_PAGE", 
    "LOAD_WINDOW", 
    "MAPBOX", 
    "MAPS_TRAINING", 
    "MODES_BITMASK", 
    "PRE_QUEUE", 
    "PRE_QUEUE_BITMASK", 
    "PRE_QUEUE_INTRO", 
    "RANDOM", 
    "RANGE", 
    "RANKED", 
    "SET_GLOBAL_LISTENERS", 
    "STORY_MODE", 
    "STRONGHOLD", 
    "SWITCH", 
    "TOURNAMENT", 
    "TRAINING", 
    "UNDEFINED", 
    "UNIT", 
    "UNIT_BITMASK", 
    "UNIT_BROWSER", 
    "UNIT_INTRO"
  ], 
  "bases": [
    "shared_utils.BitmaskHelper"
  ]
}

### gui.game_control.maps_training_controller.IBattleSessionProvider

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

### gui.game_control.maps_training_controller.IBattleSessionProvider.addArenaCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.maps_training_controller.IBattleSessionProvider"
}

### gui.game_control.maps_training_controller.IBattleSessionProvider.addHitDirection

- Kind: method
- Signature: (self, hitDirYaw, attackerID, damage, isBlocked, critFlags, isHighExplosive, damagedID, attackReasonID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.maps_training_controller.IBattleSessionProvider"
}

### gui.game_control.maps_training_controller.IBattleSessionProvider.addViewComponent

- Kind: method
- Signature: (self, componentID, component, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.maps_training_controller.IBattleSessionProvider"
}

### gui.game_control.maps_training_controller.IBattleSessionProvider.arenaVisitor

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.maps_training_controller.IBattleSessionProvider"
}

### gui.game_control.maps_training_controller.IBattleSessionProvider.battleCache

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.maps_training_controller.IBattleSessionProvider"
}

### gui.game_control.maps_training_controller.IBattleSessionProvider.dynamic

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.maps_training_controller.IBattleSessionProvider"
}

### gui.game_control.maps_training_controller.IBattleSessionProvider.exit

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.maps_training_controller.IBattleSessionProvider"
}

### gui.game_control.maps_training_controller.IBattleSessionProvider.getArenaDP

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.maps_training_controller.IBattleSessionProvider"
}

### gui.game_control.maps_training_controller.IBattleSessionProvider.getCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.maps_training_controller.IBattleSessionProvider"
}

### gui.game_control.maps_training_controller.IBattleSessionProvider.getExitResult

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.maps_training_controller.IBattleSessionProvider"
}

### gui.game_control.maps_training_controller.IBattleSessionProvider.handleContexChatCommand

- Kind: method
- Signature: (self, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.maps_training_controller.IBattleSessionProvider"
}

### gui.game_control.maps_training_controller.IBattleSessionProvider.handleShortcutChatCommand

- Kind: method
- Signature: (self, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.maps_training_controller.IBattleSessionProvider"
}

### gui.game_control.maps_training_controller.IBattleSessionProvider.invalidateVehicleState

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.maps_training_controller.IBattleSessionProvider"
}

### gui.game_control.maps_training_controller.IBattleSessionProvider.invitations

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.maps_training_controller.IBattleSessionProvider"
}

### gui.game_control.maps_training_controller.IBattleSessionProvider.isReplayPlaying

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.maps_training_controller.IBattleSessionProvider"
}

### gui.game_control.maps_training_controller.IBattleSessionProvider.movingToRespawnBase

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.maps_training_controller.IBattleSessionProvider"
}

### gui.game_control.maps_training_controller.IBattleSessionProvider.registerViewComponents

- Kind: method
- Signature: (self, *data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.maps_training_controller.IBattleSessionProvider"
}

### gui.game_control.maps_training_controller.IBattleSessionProvider.registerViewComponentsCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.maps_training_controller.IBattleSessionProvider"
}

### gui.game_control.maps_training_controller.IBattleSessionProvider.removeArenaCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.maps_training_controller.IBattleSessionProvider"
}

### gui.game_control.maps_training_controller.IBattleSessionProvider.removeViewComponent

- Kind: method
- Signature: (self, componentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.maps_training_controller.IBattleSessionProvider"
}

### gui.game_control.maps_training_controller.IBattleSessionProvider.repairPointAction

- Kind: method
- Signature: (self, repairPointIndex, action, nextActionTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.maps_training_controller.IBattleSessionProvider"
}

### gui.game_control.maps_training_controller.IBattleSessionProvider.sendRequest

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.maps_training_controller.IBattleSessionProvider"
}

### gui.game_control.maps_training_controller.IBattleSessionProvider.setPlayerVehicle

- Kind: method
- Signature: (self, vID, vDesc)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.maps_training_controller.IBattleSessionProvider"
}

### gui.game_control.maps_training_controller.IBattleSessionProvider.setVehicleHealth

- Kind: method
- Signature: (self, isPlayerVehicle, vehicleID, newHealth, attackerID, attackReasonID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.maps_training_controller.IBattleSessionProvider"
}

### gui.game_control.maps_training_controller.IBattleSessionProvider.shared

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.maps_training_controller.IBattleSessionProvider"
}

### gui.game_control.maps_training_controller.IBattleSessionProvider.start

- Kind: method
- Signature: (self, setup)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.maps_training_controller.IBattleSessionProvider"
}

### gui.game_control.maps_training_controller.IBattleSessionProvider.startVehicleVisual

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.maps_training_controller.IBattleSessionProvider"
}

### gui.game_control.maps_training_controller.IBattleSessionProvider.stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.maps_training_controller.IBattleSessionProvider"
}

### gui.game_control.maps_training_controller.IBattleSessionProvider.stopVehicleVisual

- Kind: method
- Signature: (self, vehicleID, isPlayerVehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.maps_training_controller.IBattleSessionProvider"
}

### gui.game_control.maps_training_controller.IBattleSessionProvider.switchToPostmortem

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.maps_training_controller.IBattleSessionProvider"
}

### gui.game_control.maps_training_controller.IBattleSessionProvider.switchVehicle

- Kind: method
- Signature: (self, vehicleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.maps_training_controller.IBattleSessionProvider"
}

### gui.game_control.maps_training_controller.IBattleSessionProvider.updateAvatarPrivateStats

- Kind: method
- Signature: (self, stats)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.maps_training_controller.IBattleSessionProvider"
}

### gui.game_control.maps_training_controller.IBattleSessionProvider.updateObservedVehicleData

- Kind: method
- Signature: (self, vID, extraData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.maps_training_controller.IBattleSessionProvider"
}

### gui.game_control.maps_training_controller.IBattleSessionProvider.updateVehicleEffects

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.maps_training_controller.IBattleSessionProvider"
}

### gui.game_control.maps_training_controller.IBattleSessionProvider.updateVehicleQuickShellChanger

- Kind: method
- Signature: (self, isActive)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.maps_training_controller.IBattleSessionProvider"
}

### gui.game_control.maps_training_controller.ICustomizationService

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 57, 
  "attribute_names": [
    "buyItems", 
    "changeStyleProgressionLevelPreview", 
    "closeCustomization", 
    "createCtx", 
    "destroyCtx", 
    "fini", 
    "getAnchorParams", 
    "getCamouflages", 
    "getCtx", 
    "getCurrentOutfit", 
    "getCurrentProgressionStyleLevel", 
    "getCurrentStyle", 
    "getCustomOutfit", 
    "getEmptyOutfit", 
    "getEmptyOutfitWithNationalEmblems", 
    "getHightlighter", 
    "getItemByCD", 
    "getItemByID", 
    "getItemCDByQuestID", 
    "getItems", 
    "getPaints", 
    "getPointForRegionLeaderLine", 
    "getQuestsForProgressionItem", 
    "getSelectionMode", 
    "getStyleItemByQuestID", 
    "getStyles", 
    "getTypedItemsByCDs", 
    "highlightRegions", 
    "init", 
    "isOver3dScene", 
    "isProgressionQuests", 
    "isRegionSelected", 
    "isStyleInstalled", 
    "lastAppliedSeason", 
    "onCustomizationHelperRecreated", 
    "onOutfitChanged", 
    "onRegionHighlighted", 
    "onVisibilityChanged", 
    "removeAdditionalProgressionData", 
    "resetHighlighting", 
    "resumeHighlighter", 
    "saveLastWrittenDataFromCtx", 
    "selectRegions", 
    "sellItem", 
    "setDOFenabled", 
    "setDOFparams", 
    "setSelectHighlighting", 
    "setSelectingRegionEnabled", 
    "showCustomization", 
    "startHighlighter", 
    "stopHighlighter", 
    "suspendHighlighter", 
    "tryOnOutfit"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.game_control.maps_training_controller.ICustomizationService.buyItems

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.maps_training_controller.ICustomizationService"
}

### gui.game_control.maps_training_controller.ICustomizationService.changeStyleProgressionLevelPreview

- Kind: method
- Signature: (self, level)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.maps_training_controller.ICustomizationService"
}

### gui.game_control.maps_training_controller.ICustomizationService.closeCustomization

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.maps_training_controller.ICustomizationService"
}

### gui.game_control.maps_training_controller.ICustomizationService.createCtx

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.maps_training_controller.ICustomizationService"
}

### gui.game_control.maps_training_controller.ICustomizationService.destroyCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.maps_training_controller.ICustomizationService"
}

### gui.game_control.maps_training_controller.ICustomizationService.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.maps_training_controller.ICustomizationService"
}

### gui.game_control.maps_training_controller.ICustomizationService.getAnchorParams

- Kind: method
- Signature: (self, areaId, slotId, regionId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.maps_training_controller.ICustomizationService"
}

### gui.game_control.maps_training_controller.ICustomizationService.getCamouflages

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.maps_training_controller.ICustomizationService"
}

### gui.game_control.maps_training_controller.ICustomizationService.getCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.maps_training_controller.ICustomizationService"
}

### gui.game_control.maps_training_controller.ICustomizationService.getCurrentOutfit

- Kind: method
- Signature: (self, season)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.maps_training_controller.ICustomizationService"
}

### gui.game_control.maps_training_controller.ICustomizationService.getCurrentProgressionStyleLevel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.maps_training_controller.ICustomizationService"
}

### gui.game_control.maps_training_controller.ICustomizationService.getCurrentStyle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.maps_training_controller.ICustomizationService"
}

### gui.game_control.maps_training_controller.ICustomizationService.getCustomOutfit

- Kind: method
- Signature: (self, season)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.maps_training_controller.ICustomizationService"
}

### gui.game_control.maps_training_controller.ICustomizationService.getEmptyOutfit

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.maps_training_controller.ICustomizationService"
}

### gui.game_control.maps_training_controller.ICustomizationService.getEmptyOutfitWithNationalEmblems

- Kind: method
- Signature: (self, vehicleCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.maps_training_controller.ICustomizationService"
}

### gui.game_control.maps_training_controller.ICustomizationService.getHightlighter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.maps_training_controller.ICustomizationService"
}

### gui.game_control.maps_training_controller.ICustomizationService.getItemByCD

- Kind: method
- Signature: (self, itemCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.maps_training_controller.ICustomizationService"
}

### gui.game_control.maps_training_controller.ICustomizationService.getItemByID

- Kind: method
- Signature: (self, itemTypeID, itemID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.maps_training_controller.ICustomizationService"
}

### gui.game_control.maps_training_controller.ICustomizationService.getItemCDByQuestID

- Kind: method
- Signature: (self, eventID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.maps_training_controller.ICustomizationService"
}

### gui.game_control.maps_training_controller.ICustomizationService.getItems

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.maps_training_controller.ICustomizationService"
}

### gui.game_control.maps_training_controller.ICustomizationService.getPaints

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.maps_training_controller.ICustomizationService"
}

### gui.game_control.maps_training_controller.ICustomizationService.getPointForRegionLeaderLine

- Kind: method
- Signature: (self, areaId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.maps_training_controller.ICustomizationService"
}

### gui.game_control.maps_training_controller.ICustomizationService.getQuestsForProgressionItem

- Kind: method
- Signature: (self, itemCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.maps_training_controller.ICustomizationService"
}

### gui.game_control.maps_training_controller.ICustomizationService.getSelectionMode

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.maps_training_controller.ICustomizationService"
}

### gui.game_control.maps_training_controller.ICustomizationService.getStyleItemByQuestID

- Kind: method
- Signature: (self, eventID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.maps_training_controller.ICustomizationService"
}

### gui.game_control.maps_training_controller.ICustomizationService.getStyles

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.maps_training_controller.ICustomizationService"
}

### gui.game_control.maps_training_controller.ICustomizationService.getTypedItemsByCDs

- Kind: method
- Signature: (self, itemTypeID, itemCDs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.maps_training_controller.ICustomizationService"
}

### gui.game_control.maps_training_controller.ICustomizationService.highlightRegions

- Kind: method
- Signature: (self, regionsMask)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.maps_training_controller.ICustomizationService"
}

### gui.game_control.maps_training_controller.ICustomizationService.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.maps_training_controller.ICustomizationService"
}

### gui.game_control.maps_training_controller.ICustomizationService.isOver3dScene

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.maps_training_controller.ICustomizationService"
}

### gui.game_control.maps_training_controller.ICustomizationService.isProgressionQuests

- Kind: method
- Signature: (self, eventID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.maps_training_controller.ICustomizationService"
}

### gui.game_control.maps_training_controller.ICustomizationService.isRegionSelected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.maps_training_controller.ICustomizationService"
}

### gui.game_control.maps_training_controller.ICustomizationService.isStyleInstalled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.maps_training_controller.ICustomizationService"
}

### gui.game_control.maps_training_controller.ICustomizationService.lastAppliedSeason

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.maps_training_controller.ICustomizationService"
}

### gui.game_control.maps_training_controller.ICustomizationService.removeAdditionalProgressionData

- Kind: method
- Signature: (outfit, style, vehCD, season)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.maps_training_controller.ICustomizationService"
}

### gui.game_control.maps_training_controller.ICustomizationService.resetHighlighting

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.maps_training_controller.ICustomizationService"
}

### gui.game_control.maps_training_controller.ICustomizationService.resumeHighlighter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.maps_training_controller.ICustomizationService"
}

### gui.game_control.maps_training_controller.ICustomizationService.saveLastWrittenDataFromCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.maps_training_controller.ICustomizationService"
}

### gui.game_control.maps_training_controller.ICustomizationService.selectRegions

- Kind: method
- Signature: (self, regionsMask)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.maps_training_controller.ICustomizationService"
}

### gui.game_control.maps_training_controller.ICustomizationService.sellItem

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.maps_training_controller.ICustomizationService"
}

### gui.game_control.maps_training_controller.ICustomizationService.setDOFenabled

- Kind: method
- Signature: (self, enable)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.maps_training_controller.ICustomizationService"
}

### gui.game_control.maps_training_controller.ICustomizationService.setDOFparams

- Kind: method
- Signature: (self, params)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.maps_training_controller.ICustomizationService"
}

### gui.game_control.maps_training_controller.ICustomizationService.setSelectHighlighting

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.maps_training_controller.ICustomizationService"
}

### gui.game_control.maps_training_controller.ICustomizationService.setSelectingRegionEnabled

- Kind: method
- Signature: (self, enable)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.maps_training_controller.ICustomizationService"
}

### gui.game_control.maps_training_controller.ICustomizationService.showCustomization

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.maps_training_controller.ICustomizationService"
}

### gui.game_control.maps_training_controller.ICustomizationService.startHighlighter

- Kind: method
- Signature: (self, mode)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.maps_training_controller.ICustomizationService"
}

### gui.game_control.maps_training_controller.ICustomizationService.stopHighlighter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.maps_training_controller.ICustomizationService"
}

### gui.game_control.maps_training_controller.ICustomizationService.suspendHighlighter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.maps_training_controller.ICustomizationService"
}

### gui.game_control.maps_training_controller.ICustomizationService.tryOnOutfit

- Kind: method
- Signature: (self, outfit)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.maps_training_controller.ICustomizationService"
}

### gui.game_control.maps_training_controller.IGlobalListener

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "onPrbEntitySwitched", 
    "onPrbEntitySwitching", 
    "startGlobalListening", 
    "stopGlobalListening"
  ], 
  "bases": [
    "gui.prb_control.entities.base.legacy.listener.ILegacyListener", 
    "gui.prb_control.entities.base.unit.listener.IUnitListener", 
    "gui.prb_control.entities.base.pre_queue.listener.IPreQueueListener", 
    "gui.prb_control.entities.base.unit.listener.IStrongholdListener", 
    "gui.prb_control.entities.base.listener.IPrbListener"
  ]
}

### gui.game_control.maps_training_controller.IGlobalListener.onPrbEntitySwitched

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.maps_training_controller.IGlobalListener"
}

### gui.game_control.maps_training_controller.IGlobalListener.onPrbEntitySwitching

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.maps_training_controller.IGlobalListener"
}

### gui.game_control.maps_training_controller.IGlobalListener.startGlobalListening

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.maps_training_controller.IGlobalListener"
}

### gui.game_control.maps_training_controller.IGlobalListener.stopGlobalListening

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.maps_training_controller.IGlobalListener"
}

### gui.game_control.maps_training_controller.IItemsCache

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "compatVehiclesCache", 
    "fini", 
    "init", 
    "items", 
    "onDisconnected", 
    "onPMSyncCompleted", 
    "onSyncCompleted", 
    "onSyncStarted", 
    "update", 
    "waitForSync"
  ], 
  "bases": [
    "skeletons.gui.shared.utils.requesters.IRequester"
  ]
}

### gui.game_control.maps_training_controller.IItemsCache.compatVehiclesCache

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.maps_training_controller.IItemsCache"
}

### gui.game_control.maps_training_controller.IItemsCache.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.maps_training_controller.IItemsCache"
}

### gui.game_control.maps_training_controller.IItemsCache.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.maps_training_controller.IItemsCache"
}

### gui.game_control.maps_training_controller.IItemsCache.items

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.maps_training_controller.IItemsCache"
}

### gui.game_control.maps_training_controller.IItemsCache.onDisconnected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.maps_training_controller.IItemsCache"
}

### gui.game_control.maps_training_controller.IItemsCache.update

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.maps_training_controller.IItemsCache"
}

### gui.game_control.maps_training_controller.IItemsCache.waitForSync

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.maps_training_controller.IItemsCache"
}

### gui.game_control.maps_training_controller.ILobbyContext

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 38, 
  "attribute_names": [
    "addFightButtonConfirmator", 
    "addHeaderNavigationConfirmator", 
    "addPlatoonCreationConfirmator", 
    "clear", 
    "collectUiStats", 
    "deleteFightButtonConfirmator", 
    "deleteHeaderNavigationConfirmator", 
    "deletePlatoonCreationConfirmator", 
    "getArenaUniqueIDByClientID", 
    "getBattlesCount", 
    "getClanAbbrev", 
    "getClientIDByArenaUniqueID", 
    "getCredentials", 
    "getGuiCtx", 
    "getPeripheryName", 
    "getPlayerFullName", 
    "getRegionCode", 
    "getServerSettings", 
    "isAccountComplete", 
    "isAnotherPeriphery", 
    "isFightButtonPressPossible", 
    "isHeaderNavigationPossible", 
    "isPeripheryAvailable", 
    "isPlatoonCreationPossible", 
    "needLogUXEvents", 
    "onAccountBecomePlayer", 
    "onAccountShowGUI", 
    "onServerSettingsChanged", 
    "setAccountComplete", 
    "setCredentials", 
    "setServerSettings", 
    "update", 
    "updateBattlesCount", 
    "updateGuiCtx"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.game_control.maps_training_controller.ILobbyContext.addFightButtonConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.maps_training_controller.ILobbyContext"
}

### gui.game_control.maps_training_controller.ILobbyContext.addHeaderNavigationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.maps_training_controller.ILobbyContext"
}

### gui.game_control.maps_training_controller.ILobbyContext.addPlatoonCreationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.maps_training_controller.ILobbyContext"
}

### gui.game_control.maps_training_controller.ILobbyContext.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.maps_training_controller.ILobbyContext"
}

### gui.game_control.maps_training_controller.ILobbyContext.collectUiStats

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.maps_training_controller.ILobbyContext"
}

### gui.game_control.maps_training_controller.ILobbyContext.deleteFightButtonConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.maps_training_controller.ILobbyContext"
}

### gui.game_control.maps_training_controller.ILobbyContext.deleteHeaderNavigationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.maps_training_controller.ILobbyContext"
}

### gui.game_control.maps_training_controller.ILobbyContext.deletePlatoonCreationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.maps_training_controller.ILobbyContext"
}

### gui.game_control.maps_training_controller.ILobbyContext.getArenaUniqueIDByClientID

- Kind: method
- Signature: (self, clientArenaID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.maps_training_controller.ILobbyContext"
}

### gui.game_control.maps_training_controller.ILobbyContext.getBattlesCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.maps_training_controller.ILobbyContext"
}

### gui.game_control.maps_training_controller.ILobbyContext.getClanAbbrev

- Kind: method
- Signature: (self, clanInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.maps_training_controller.ILobbyContext"
}

### gui.game_control.maps_training_controller.ILobbyContext.getClientIDByArenaUniqueID

- Kind: method
- Signature: (self, arenaUniqueID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.maps_training_controller.ILobbyContext"
}

### gui.game_control.maps_training_controller.ILobbyContext.getCredentials

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.maps_training_controller.ILobbyContext"
}

### gui.game_control.maps_training_controller.ILobbyContext.getGuiCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.maps_training_controller.ILobbyContext"
}

### gui.game_control.maps_training_controller.ILobbyContext.getPeripheryName

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.maps_training_controller.ILobbyContext"
}

### gui.game_control.maps_training_controller.ILobbyContext.getPlayerFullName

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.maps_training_controller.ILobbyContext"
}

### gui.game_control.maps_training_controller.ILobbyContext.getRegionCode

- Kind: method
- Signature: (self, dbID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.maps_training_controller.ILobbyContext"
}

### gui.game_control.maps_training_controller.ILobbyContext.getServerSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.maps_training_controller.ILobbyContext"
}

### gui.game_control.maps_training_controller.ILobbyContext.isAccountComplete

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.maps_training_controller.ILobbyContext"
}

### gui.game_control.maps_training_controller.ILobbyContext.isAnotherPeriphery

- Kind: method
- Signature: (self, peripheryID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.maps_training_controller.ILobbyContext"
}

### gui.game_control.maps_training_controller.ILobbyContext.isFightButtonPressPossible

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.maps_training_controller.ILobbyContext"
}

### gui.game_control.maps_training_controller.ILobbyContext.isHeaderNavigationPossible

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.maps_training_controller.ILobbyContext"
}

### gui.game_control.maps_training_controller.ILobbyContext.isPeripheryAvailable

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.maps_training_controller.ILobbyContext"
}

### gui.game_control.maps_training_controller.ILobbyContext.isPlatoonCreationPossible

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.maps_training_controller.ILobbyContext"
}

### gui.game_control.maps_training_controller.ILobbyContext.needLogUXEvents

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.maps_training_controller.ILobbyContext"
}

### gui.game_control.maps_training_controller.ILobbyContext.onAccountBecomePlayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.maps_training_controller.ILobbyContext"
}

### gui.game_control.maps_training_controller.ILobbyContext.onAccountShowGUI

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.maps_training_controller.ILobbyContext"
}

### gui.game_control.maps_training_controller.ILobbyContext.setAccountComplete

- Kind: method
- Signature: (self, isComplete)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.maps_training_controller.ILobbyContext"
}

### gui.game_control.maps_training_controller.ILobbyContext.setCredentials

- Kind: method
- Signature: (self, login, token)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.maps_training_controller.ILobbyContext"
}

### gui.game_control.maps_training_controller.ILobbyContext.setServerSettings

- Kind: method
- Signature: (self, serverSettings)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.maps_training_controller.ILobbyContext"
}

### gui.game_control.maps_training_controller.ILobbyContext.update

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.maps_training_controller.ILobbyContext"
}

### gui.game_control.maps_training_controller.ILobbyContext.updateBattlesCount

- Kind: method
- Signature: (self, battlesCount, epicBattlesCount)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.maps_training_controller.ILobbyContext"
}

### gui.game_control.maps_training_controller.ILobbyContext.updateGuiCtx

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.maps_training_controller.ILobbyContext"
}

### gui.game_control.maps_training_controller.IMapsTrainingController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 24, 
  "attribute_names": [
    "getConfig", 
    "getPageCtx", 
    "getSelectedMap", 
    "getSelectedTeam", 
    "getSelectedVehicle", 
    "isMapsTrainingEnabled", 
    "isMapsTrainingPrbActive", 
    "isValid", 
    "onEnter", 
    "onExit", 
    "onUpdated", 
    "preferences", 
    "requestInitialDataFromServer", 
    "reset", 
    "selectMapsTrainingMode", 
    "selectRandomMode", 
    "setExitSoundState", 
    "setSelectedMap", 
    "setSelectedTeam", 
    "setSelectedVehicle", 
    "showMapsTrainingQueue", 
    "updateSelectedVehicle"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

### gui.game_control.maps_training_controller.IMapsTrainingController.getConfig

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.maps_training_controller.IMapsTrainingController"
}

### gui.game_control.maps_training_controller.IMapsTrainingController.getPageCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.maps_training_controller.IMapsTrainingController"
}

### gui.game_control.maps_training_controller.IMapsTrainingController.getSelectedMap

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.maps_training_controller.IMapsTrainingController"
}

### gui.game_control.maps_training_controller.IMapsTrainingController.getSelectedTeam

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.maps_training_controller.IMapsTrainingController"
}

### gui.game_control.maps_training_controller.IMapsTrainingController.getSelectedVehicle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.maps_training_controller.IMapsTrainingController"
}

### gui.game_control.maps_training_controller.IMapsTrainingController.isMapsTrainingEnabled

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.maps_training_controller.IMapsTrainingController"
}

### gui.game_control.maps_training_controller.IMapsTrainingController.isMapsTrainingPrbActive

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.maps_training_controller.IMapsTrainingController"
}

### gui.game_control.maps_training_controller.IMapsTrainingController.isValid

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.maps_training_controller.IMapsTrainingController"
}

### gui.game_control.maps_training_controller.IMapsTrainingController.onEnter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.maps_training_controller.IMapsTrainingController"
}

### gui.game_control.maps_training_controller.IMapsTrainingController.onExit

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.maps_training_controller.IMapsTrainingController"
}

### gui.game_control.maps_training_controller.IMapsTrainingController.preferences

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.maps_training_controller.IMapsTrainingController"
}

### gui.game_control.maps_training_controller.IMapsTrainingController.requestInitialDataFromServer

- Kind: method
- Signature: (self, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.maps_training_controller.IMapsTrainingController"
}

### gui.game_control.maps_training_controller.IMapsTrainingController.reset

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.maps_training_controller.IMapsTrainingController"
}

### gui.game_control.maps_training_controller.IMapsTrainingController.selectMapsTrainingMode

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.maps_training_controller.IMapsTrainingController"
}

### gui.game_control.maps_training_controller.IMapsTrainingController.selectRandomMode

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.maps_training_controller.IMapsTrainingController"
}

### gui.game_control.maps_training_controller.IMapsTrainingController.setExitSoundState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.maps_training_controller.IMapsTrainingController"
}

### gui.game_control.maps_training_controller.IMapsTrainingController.setSelectedMap

- Kind: method
- Signature: (self, mapName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.maps_training_controller.IMapsTrainingController"
}

### gui.game_control.maps_training_controller.IMapsTrainingController.setSelectedTeam

- Kind: method
- Signature: (self, team)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.maps_training_controller.IMapsTrainingController"
}

### gui.game_control.maps_training_controller.IMapsTrainingController.setSelectedVehicle

- Kind: method
- Signature: (self, vehicleName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.maps_training_controller.IMapsTrainingController"
}

### gui.game_control.maps_training_controller.IMapsTrainingController.showMapsTrainingQueue

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.maps_training_controller.IMapsTrainingController"
}

### gui.game_control.maps_training_controller.IMapsTrainingController.updateSelectedVehicle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.maps_training_controller.IMapsTrainingController"
}

### gui.game_control.maps_training_controller.LOG_ERROR

- Kind: function
- Signature: (msg, *kargs, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.game_control.maps_training_controller.MapsTrainingClientSettings

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "load", 
    "resetSessionFilters", 
    "save"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.game_control.maps_training_controller.MapsTrainingClientSettings.load

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.maps_training_controller.MapsTrainingClientSettings"
}

### gui.game_control.maps_training_controller.MapsTrainingClientSettings.resetSessionFilters

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.maps_training_controller.MapsTrainingClientSettings"
}

### gui.game_control.maps_training_controller.MapsTrainingClientSettings.save

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.maps_training_controller.MapsTrainingClientSettings"
}

### gui.game_control.maps_training_controller.MapsTrainingController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 46, 
  "attribute_names": [
    "_MapsTrainingController__clear", 
    "_MapsTrainingController__itemsCache", 
    "_MapsTrainingController__onC11nVisibilityChanged", 
    "_MapsTrainingController__onSelectVehicleInHangar", 
    "_MapsTrainingController__onServerSettingChanged", 
    "_MapsTrainingController__parseConfiguration", 
    "_MapsTrainingController__processConfiguration", 
    "_MapsTrainingController__restoreConfigFromReplay", 
    "_UNDEFINED_VALUE", 
    "_hideVehicle", 
    "_showVehicle", 
    "c11nService", 
    "fini", 
    "getConfig", 
    "getPageCtx", 
    "getSelectedMap", 
    "getSelectedTeam", 
    "getSelectedVehicle", 
    "ifEnabled", 
    "ifMapsTrainingPrbActive", 
    "init", 
    "isMapsTrainingEnabled", 
    "isMapsTrainingPrbActive", 
    "isValid", 
    "lobbyContext", 
    "onAccountBecomeNonPlayer", 
    "onAvatarBecomePlayer", 
    "onDisconnected", 
    "onEnter", 
    "onExit", 
    "onLobbyInited", 
    "preferences", 
    "requestInitialDataFromServer", 
    "reset", 
    "selectMapsTrainingMode", 
    "selectRandomMode", 
    "sessionProvider", 
    "setExitSoundState", 
    "setSelectedMap", 
    "setSelectedTeam", 
    "setSelectedVehicle", 
    "showMapsTrainingQueue", 
    "updateSelectedVehicle"
  ], 
  "bases": [
    "skeletons.gui.game_control.IMapsTrainingController", 
    "gui.prb_control.entities.listener.IGlobalListener"
  ]
}

### gui.game_control.maps_training_controller.MapsTrainingController._MapsTrainingController__clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.maps_training_controller.MapsTrainingController"
}

### gui.game_control.maps_training_controller.MapsTrainingController._MapsTrainingController__onC11nVisibilityChanged

- Kind: method
- Signature: (self, inCustomisation)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.maps_training_controller.MapsTrainingController"
}

### gui.game_control.maps_training_controller.MapsTrainingController._MapsTrainingController__onSelectVehicleInHangar

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.maps_training_controller.MapsTrainingController"
}

### gui.game_control.maps_training_controller.MapsTrainingController._MapsTrainingController__onServerSettingChanged

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.maps_training_controller.MapsTrainingController"
}

### gui.game_control.maps_training_controller.MapsTrainingController._MapsTrainingController__parseConfiguration

- Kind: method
- Signature: (self, configuration)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.maps_training_controller.MapsTrainingController"
}

### gui.game_control.maps_training_controller.MapsTrainingController._MapsTrainingController__processConfiguration

- Kind: method
- Signature: (self, callback, code, errStr, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.maps_training_controller.MapsTrainingController"
}

### gui.game_control.maps_training_controller.MapsTrainingController._MapsTrainingController__restoreConfigFromReplay

- Kind: method
- Signature: (self, config)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.maps_training_controller.MapsTrainingController"
}

### gui.game_control.maps_training_controller.MapsTrainingController._hideVehicle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.maps_training_controller.MapsTrainingController"
}

### gui.game_control.maps_training_controller.MapsTrainingController._showVehicle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.maps_training_controller.MapsTrainingController"
}

### gui.game_control.maps_training_controller.MapsTrainingController.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.maps_training_controller.MapsTrainingController"
}

### gui.game_control.maps_training_controller.MapsTrainingController.getConfig

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.maps_training_controller.MapsTrainingController"
}

### gui.game_control.maps_training_controller.MapsTrainingController.getPageCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.maps_training_controller.MapsTrainingController"
}

### gui.game_control.maps_training_controller.MapsTrainingController.getSelectedMap

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.maps_training_controller.MapsTrainingController"
}

### gui.game_control.maps_training_controller.MapsTrainingController.getSelectedTeam

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.maps_training_controller.MapsTrainingController"
}

### gui.game_control.maps_training_controller.MapsTrainingController.getSelectedVehicle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.maps_training_controller.MapsTrainingController"
}

### gui.game_control.maps_training_controller.MapsTrainingController.ifEnabled

- Kind: method
- Signature: (func)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.maps_training_controller.MapsTrainingController"
}

### gui.game_control.maps_training_controller.MapsTrainingController.ifMapsTrainingPrbActive

- Kind: method
- Signature: (func)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.maps_training_controller.MapsTrainingController"
}

### gui.game_control.maps_training_controller.MapsTrainingController.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.maps_training_controller.MapsTrainingController"
}

### gui.game_control.maps_training_controller.MapsTrainingController.isMapsTrainingEnabled

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.maps_training_controller.MapsTrainingController"
}

### gui.game_control.maps_training_controller.MapsTrainingController.isMapsTrainingPrbActive

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.maps_training_controller.MapsTrainingController"
}

### gui.game_control.maps_training_controller.MapsTrainingController.isValid

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.maps_training_controller.MapsTrainingController"
}

### gui.game_control.maps_training_controller.MapsTrainingController.onAccountBecomeNonPlayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.maps_training_controller.MapsTrainingController"
}

### gui.game_control.maps_training_controller.MapsTrainingController.onAvatarBecomePlayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.maps_training_controller.MapsTrainingController"
}

### gui.game_control.maps_training_controller.MapsTrainingController.onDisconnected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.maps_training_controller.MapsTrainingController"
}

### gui.game_control.maps_training_controller.MapsTrainingController.onEnter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.maps_training_controller.MapsTrainingController"
}

### gui.game_control.maps_training_controller.MapsTrainingController.onExit

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.maps_training_controller.MapsTrainingController"
}

### gui.game_control.maps_training_controller.MapsTrainingController.onLobbyInited

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.maps_training_controller.MapsTrainingController"
}

### gui.game_control.maps_training_controller.MapsTrainingController.preferences

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.maps_training_controller.MapsTrainingController"
}

### gui.game_control.maps_training_controller.MapsTrainingController.requestInitialDataFromServer

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.maps_training_controller.MapsTrainingController"
}

### gui.game_control.maps_training_controller.MapsTrainingController.reset

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.maps_training_controller.MapsTrainingController"
}

### gui.game_control.maps_training_controller.MapsTrainingController.selectMapsTrainingMode

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.maps_training_controller.MapsTrainingController"
}

### gui.game_control.maps_training_controller.MapsTrainingController.selectRandomMode

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.maps_training_controller.MapsTrainingController"
}

### gui.game_control.maps_training_controller.MapsTrainingController.setExitSoundState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.maps_training_controller.MapsTrainingController"
}

### gui.game_control.maps_training_controller.MapsTrainingController.setSelectedMap

- Kind: method
- Signature: (self, mapName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.maps_training_controller.MapsTrainingController"
}

### gui.game_control.maps_training_controller.MapsTrainingController.setSelectedTeam

- Kind: method
- Signature: (self, team)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.maps_training_controller.MapsTrainingController"
}

### gui.game_control.maps_training_controller.MapsTrainingController.setSelectedVehicle

- Kind: method
- Signature: (self, vehicleName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.maps_training_controller.MapsTrainingController"
}

### gui.game_control.maps_training_controller.MapsTrainingController.showMapsTrainingQueue

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.maps_training_controller.MapsTrainingController"
}

### gui.game_control.maps_training_controller.MapsTrainingController.updateSelectedVehicle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.maps_training_controller.MapsTrainingController"
}

### gui.game_control.maps_training_controller.MapsTrainingSound

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "COMMON_SOUND_SPACE", 
    "COMPLETE_ITEM", 
    "ENTER_EVENT", 
    "EXIT_EVENT", 
    "GAMEMODE_DEFAULT", 
    "GAMEMODE_GROUP", 
    "GAMEMODE_STATE", 
    "HANGAR_GROUP", 
    "HANGAR_STATE", 
    "MAP_CHOICE_ENTER", 
    "MAP_CHOICE_EXIT", 
    "onSelectedMap"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### gui.game_control.maps_training_controller.MapsTrainingSound.onSelectedMap

- Kind: method
- Signature: (isSelected)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.maps_training_controller.MapsTrainingSound"
}

### gui.game_control.maps_training_controller.PREBATTLE_ACTION_NAME

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 38, 
  "attribute_names": [
    "BATTLE_ROYALE", 
    "BATTLE_ROYALE_SQUAD", 
    "BATTLE_ROYALE_TOURNAMENT", 
    "CLAN", 
    "COMP7", 
    "COMP7_LIGHT", 
    "COMP7_LIGHT_SQUAD", 
    "COMP7_SQUAD", 
    "EPIC", 
    "EPIC_TRAINING_LIST", 
    "EVENT_BATTLE", 
    "EVENT_SQUAD", 
    "E_SPORT", 
    "FUN_RANDOM", 
    "FUN_RANDOM_SQUAD", 
    "GRINCH", 
    "GRINCH_SQUAD", 
    "LAST_STAND", 
    "LAST_STAND_SQUAD", 
    "MAPBOX", 
    "MAPBOX_SQUAD", 
    "MAPS_TRAINING", 
    "PUBLICS_LIST", 
    "RANDOM", 
    "RANKED", 
    "SPEC_BATTLES_LIST", 
    "SQUAD", 
    "STORY_MODE", 
    "STRONGHOLD", 
    "STRONGHOLDS_BATTLES_LIST", 
    "TOURNAMENT", 
    "TRAININGS_LIST", 
    "UNDEFINED", 
    "WINBACK"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.game_control.maps_training_controller.PrbAction

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "accountsToInvite", 
    "actionName", 
    "extData", 
    "mmData"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.game_control.maps_training_controller.REQUEST_COOLDOWN

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 86, 
  "attribute_names": [
    "ABILITIES", 
    "ANONYMIZER", 
    "APPLY_ADDITIONAL_XP", 
    "BADGES", 
    "BLUEPRINTS_CONVERT_SALE", 
    "BPF_COMMAND", 
    "BPF_SEEN", 
    "BUY_BATTLE_PASS", 
    "BUY_BATTLE_PASS_LEVELS", 
    "CALL_GM_METHOD", 
    "CHANGE_EVENT_ENQUEUE_DATA", 
    "CLIENT_LOG_UX_DATA_COOLDOWN", 
    "CLIENT_LOG_XMPP_DATA_COOLDOWN", 
    "CMD_BUY_VEHICLE", 
    "CMD_CHALLENGES_CHEAT", 
    "CMD_CHALLENGE_ACTIVATE", 
    "CMD_CHALLENGE_RESTART", 
    "CMD_CHALLENGE_SURRENDER", 
    "CMD_EASY_TANK_EQUIP_APPLY", 
    "CMD_EQUIP_OPT_DEVS_SEQUENCE", 
    "CMD_EQUIP_TMAN", 
    "CMD_EXCHANGE", 
    "CMD_FREE_XP_CONV", 
    "CMD_PET_SYSTEM_ADD_SYNERGY", 
    "CMD_PET_SYSTEM_BUY_PET", 
    "CMD_PET_SYSTEM_INTERACT_WITH_EVENT", 
    "CMD_PET_SYSTEM_SELECT_ACTIVE_PET", 
    "CMD_PET_SYSTEM_SELECT_ACTIVE_PET_BONUS", 
    "CMD_PET_SYSTEM_SELECT_PET_NAME", 
    "CMD_PET_SYSTEM_SELECT_PET_STATE_BEHAVIOR", 
    "CMD_REMOVE_ONBOARDING", 
    "CMD_SELLING", 
    "CMD_TMAN_RESTORE", 
    "COMPLEX_OPERATION", 
    "CREW_BOOKS", 
    "CREW_SKINS", 
    "DISMOUNT_ENHANCEMENT", 
    "EQUIP_ENHANCEMENT", 
    "EQUIP_OPTDEV", 
    "FILL_ALL_TANKMEN_SKILLS", 
    "FLUSH_RELATIONS", 
    "FL_REWARD", 
    "GM_KEEP_ALIVE", 
    "LOOTBOX", 
    "LOOTBOX_REROLL", 
    "MAKE_DENUNCIATION", 
    "MAPS_TRAINING_INITIAL_CONFIGURATION", 
    "NATION_CHANGE", 
    "PAWN_FREE_AWARD_LIST", 
    "PLAYERS_GLOBAL_RATING", 
    "PLAYER_CLAN_INFO", 
    "PLAYER_DOSSIER", 
    "PLAYER_GLOBAL_RATING", 
    "POST_PROGRESSION_BASE", 
    "POST_PROGRESSION_CELL", 
    "PREBATTLE_CREATION", 
    "PREBATTLE_INVITES", 
    "PREBATTLE_JOIN", 
    "PREBATTLE_NOT_READY", 
    "PREBATTLE_TEAM_NOT_READY", 
    "PREFERRED_MAPS", 
    "RECEIVE_OFFER_GIFT", 
    "RECEIVE_OFFER_GIFT_MULTIPLE", 
    "REPAIR_VEHICLE", 
    "REQUEST_CHAT_TOKEN", 
    "REQUEST_TOKEN", 
    "REQUEST_WEB_TOKEN", 
    "RESET_ALL_TANKMEN_SKILLS", 
    "RUN_QUEST", 
    "SEND_INVITATION_COOLDOWN", 
    "SET_ACHIEVEMENTS20_LAYOUT", 
    "SET_OFFER_BANNER_SEEN", 
    "SET_VIVOX_PRESENCE", 
    "SINGLE_TOKEN", 
    "SYNC_GIFTS", 
    "TANKMAN_RESPECIALIZE", 
    "UNIT_BROWSER_REFRESH", 
    "UNIT_CHANGE_FLAGS", 
    "UNIT_SET_READY", 
    "UNIT_UPDATE_EXTRAS", 
    "UPDATE_IN_BATTLE_PLAYER_RELATIONS", 
    "VEHICLE_BAN_SELECTION", 
    "VEHICLE_IN_BATTLE_SWITCH", 
    "WATCH_REPLAY"
  ], 
  "bases": []
}

### gui.game_control.maps_training_controller.condition

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.game_control.maps_training_controller.g_currentPreviewVehicle

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 15, 
  "attribute_names": [
    {
      "name": "onVehicleInventoryChanged", 
      "type": "Event.Event"
    }, 
    {
      "name": "_CurrentPreviewVehicle__defaultItem", 
      "type": "__builtin__.NoneType"
    }, 
    {
      "name": "_CurrentPreviewVehicle__vehAppearance", 
      "type": "__builtin__.NoneType"
    }, 
    {
      "name": "onVehicleUnlocked", 
      "type": "Event.Event"
    }, 
    {
      "name": "onPostProgressionChanged", 
      "type": "Event.Event"
    }, 
    {
      "name": "_CachedVehicle__changeCallbackID", 
      "type": "__builtin__.NoneType"
    }, 
    {
      "name": "onSelected", 
      "type": "Event.Event"
    }, 
    {
      "name": "_CurrentPreviewVehicle__item", 
      "type": "__builtin__.NoneType"
    }, 
    {
      "name": "_CurrentPreviewVehicle__isHeroTank", 
      "type": "__builtin__.bool"
    }, 
    {
      "name": "onChanged", 
      "type": "Event.Event"
    }, 
    {
      "name": "_CachedVehicle__onVehicleChangedCallback", 
      "type": "__builtin__.NoneType"
    }, 
    {
      "name": "_eManager", 
      "type": "Event.EventManager"
    }, 
    {
      "name": "onChangeStarted", 
      "type": "Event.Event"
    }, 
    {
      "name": "onHeroStateUpdated", 
      "type": "Event.Event"
    }, 
    {
      "name": "onComponentInstalled", 
      "type": "Event.Event"
    }
  ], 
  "class": "CurrentVehicle._CurrentPreviewVehicle"
}

### gui.game_control.maps_training_controller.g_replayCtrl

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 39, 
  "attribute_names": [
    {
      "name": "_BattleReplay__replayCtrl", 
      "type": "BigWorld.WGReplayController"
    }, 
    {
      "name": "_BattleReplay__cameraMatrixBeforeRewind", 
      "type": "Math.Matrix"
    }, 
    {
      "name": "_BattleReplay__playbackSpeedModifiersStr", 
      "type": "__builtin__.tuple"
    }, 
    {
      "name": "_BattleReplay__updateGunOnTimeWarp", 
      "type": "__builtin__.bool"
    }, 
    {
      "name": "_BattleReplay__warpTime", 
      "type": "__builtin__.float"
    }, 
    {
      "name": "onCommandReceived", 
      "type": "Event.Event"
    }, 
    {
      "name": "_BattleReplay__playerDatabaseID", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "_BattleReplay__wasKillCamActived", 
      "type": "__builtin__.bool"
    }, 
    {
      "name": "_BattleReplay__playbackSpeedModifiers", 
      "type": "__builtin__.tuple"
    }, 
    {
      "name": "_BattleReplay__fileName", 
      "type": "__builtin__.str"
    }, 
    {
      "name": "_BattleReplay__playList", 
      "type": "__builtin__.list"
    }, 
    {
      "name": "_BattleReplay__lastObservedVehicleID", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "_BattleReplay__isAutoRecordingEnabled", 
      "type": "__builtin__.bool"
    }, 
    {
      "name": "_BattleReplay__equipmentId", 
      "type": "__builtin__.NoneType"
    }, 
    {
      "name": "_BattleReplay__isFinished", 
      "type": "__builtin__.bool"
    }, 
    {
      "name": "onAmmoSettingChanged", 
      "type": "Event.Event"
    }, 
    {
      "name": "onStopped", 
      "type": "Event.Event"
    }, 
    {
      "name": "_BattleReplay__previousPeriod", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "replayTimeout", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "_BattleReplay__playbackSpeedIdx", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "_BattleReplay__aoi", 
      "type": "BattleReplay.SimulatedAoI"
    }, 
    {
      "name": "_BattleReplay__isChatPlaybackEnabled", 
      "type": "__builtin__.bool"
    }, 
    {
      "name": "_BattleReplay__quitAfterStop", 
      "type": "__builtin__.bool"
    }, 
    {
      "name": "_BattleReplay__gunWasLockedBeforePause", 
      "type": "__builtin__.bool"
    }, 
    {
      "name": "_BattleReplay__enableTimeWarp", 
      "type": "__builtin__.bool"
    }, 
    {
      "name": "_BattleReplay__isFinishAfterKillCamEnds", 
      "type": "__builtin__.bool"
    }, 
    {
      "name": "onServerAimChanged", 
      "type": "Event.Event"
    }, 
    {
      "name": "_BattleReplay__arenaPeriod", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "_BattleReplay__arenaStartTime", 
      "type": "__builtin__.NoneType"
    }, 
    {
      "name": "_BattleReplay__savedPlaybackSpeedIdx", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "_BattleReplay__replayDir", 
      "type": "__builtin__.str"
    }, 
    {
      "name": "_BattleReplay__serverSettings", 
      "type": "__builtin__.dict"
    }, 
    {
      "name": "_BattleReplay__rewind", 
      "type": "__builtin__.bool"
    }, 
    {
      "name": "_BattleReplay__isMenuShowed", 
      "type": "__builtin__.bool"
    }, 
    {
      "name": "_BattleReplay__isPlayingPlayList", 
      "type": "__builtin__.bool"
    }, 
    {
      "name": "_BattleReplay__ctrlModeBeforeRewind", 
      "type": "__builtin__.NoneType"
    }, 
    {
      "name": "_BattleReplay__originalPickleLoads", 
      "type": "__builtin__.NoneType"
    }, 
    {
      "name": "_BattleReplay__settings", 
      "type": "ResMgr.DataSection"
    }, 
    {
      "name": "_BattleReplay__isVehicleChanging", 
      "type": "__builtin__.bool"
    }
  ], 
  "class": "BattleReplay.BattleReplay"
}

### gui.game_control.maps_training_controller.getVehicleClass

- Kind: function
- Signature: (compactDescr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.game_control.maps_training_controller.isCodeValid

- Kind: function
- Signature: (code)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.game_control.maps_training_controller.isPlayerAccount

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.game_control.maps_training_controller.partial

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

### gui.game_control.maps_training_controller.unpackMapsTrainingRewards

- Kind: function
- Signature: (rewards)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.game_control.maps_training_controller.unpackMapsTrainingScenarios

- Kind: function
- Signature: (scenarios)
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

- gui.game_control.maps_training_controller.CallbackDataNames — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.game_control.maps_training_controller.EVENT_BUS_SCOPE — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.game_control.maps_training_controller.FUNCTIONAL_FLAG — INHERITS → shared_utils.BitmaskHelper (Runtime class __bases__)
- gui.game_control.maps_training_controller.IBattleSessionProvider — DECLARES_METHOD → gui.game_control.maps_training_controller.IBattleSessionProvider.addArenaCtrl (Runtime class dictionary)
- gui.game_control.maps_training_controller.IBattleSessionProvider — DECLARES_METHOD → gui.game_control.maps_training_controller.IBattleSessionProvider.addHitDirection (Runtime class dictionary)
- gui.game_control.maps_training_controller.IBattleSessionProvider — DECLARES_METHOD → gui.game_control.maps_training_controller.IBattleSessionProvider.addViewComponent (Runtime class dictionary)
- gui.game_control.maps_training_controller.IBattleSessionProvider — DECLARES_METHOD → gui.game_control.maps_training_controller.IBattleSessionProvider.exit (Runtime class dictionary)
- gui.game_control.maps_training_controller.IBattleSessionProvider — DECLARES_METHOD → gui.game_control.maps_training_controller.IBattleSessionProvider.getArenaDP (Runtime class dictionary)
- gui.game_control.maps_training_controller.IBattleSessionProvider — DECLARES_METHOD → gui.game_control.maps_training_controller.IBattleSessionProvider.getCtx (Runtime class dictionary)
- gui.game_control.maps_training_controller.IBattleSessionProvider — DECLARES_METHOD → gui.game_control.maps_training_controller.IBattleSessionProvider.getExitResult (Runtime class dictionary)
- gui.game_control.maps_training_controller.IBattleSessionProvider — DECLARES_METHOD → gui.game_control.maps_training_controller.IBattleSessionProvider.handleContexChatCommand (Runtime class dictionary)
- gui.game_control.maps_training_controller.IBattleSessionProvider — DECLARES_METHOD → gui.game_control.maps_training_controller.IBattleSessionProvider.handleShortcutChatCommand (Runtime class dictionary)
- gui.game_control.maps_training_controller.IBattleSessionProvider — DECLARES_METHOD → gui.game_control.maps_training_controller.IBattleSessionProvider.invalidateVehicleState (Runtime class dictionary)
- gui.game_control.maps_training_controller.IBattleSessionProvider — DECLARES_METHOD → gui.game_control.maps_training_controller.IBattleSessionProvider.movingToRespawnBase (Runtime class dictionary)
- gui.game_control.maps_training_controller.IBattleSessionProvider — DECLARES_METHOD → gui.game_control.maps_training_controller.IBattleSessionProvider.registerViewComponents (Runtime class dictionary)
- gui.game_control.maps_training_controller.IBattleSessionProvider — DECLARES_METHOD → gui.game_control.maps_training_controller.IBattleSessionProvider.registerViewComponentsCtrl (Runtime class dictionary)
- gui.game_control.maps_training_controller.IBattleSessionProvider — DECLARES_METHOD → gui.game_control.maps_training_controller.IBattleSessionProvider.removeArenaCtrl (Runtime class dictionary)
- gui.game_control.maps_training_controller.IBattleSessionProvider — DECLARES_METHOD → gui.game_control.maps_training_controller.IBattleSessionProvider.removeViewComponent (Runtime class dictionary)
- gui.game_control.maps_training_controller.IBattleSessionProvider — DECLARES_METHOD → gui.game_control.maps_training_controller.IBattleSessionProvider.repairPointAction (Runtime class dictionary)
- gui.game_control.maps_training_controller.IBattleSessionProvider — DECLARES_METHOD → gui.game_control.maps_training_controller.IBattleSessionProvider.sendRequest (Runtime class dictionary)
- gui.game_control.maps_training_controller.IBattleSessionProvider — DECLARES_METHOD → gui.game_control.maps_training_controller.IBattleSessionProvider.setPlayerVehicle (Runtime class dictionary)
- gui.game_control.maps_training_controller.IBattleSessionProvider — DECLARES_METHOD → gui.game_control.maps_training_controller.IBattleSessionProvider.setVehicleHealth (Runtime class dictionary)
- gui.game_control.maps_training_controller.IBattleSessionProvider — DECLARES_METHOD → gui.game_control.maps_training_controller.IBattleSessionProvider.start (Runtime class dictionary)
- gui.game_control.maps_training_controller.IBattleSessionProvider — DECLARES_METHOD → gui.game_control.maps_training_controller.IBattleSessionProvider.startVehicleVisual (Runtime class dictionary)
- gui.game_control.maps_training_controller.IBattleSessionProvider — DECLARES_METHOD → gui.game_control.maps_training_controller.IBattleSessionProvider.stop (Runtime class dictionary)
- gui.game_control.maps_training_controller.IBattleSessionProvider — DECLARES_METHOD → gui.game_control.maps_training_controller.IBattleSessionProvider.stopVehicleVisual (Runtime class dictionary)
- gui.game_control.maps_training_controller.IBattleSessionProvider — DECLARES_METHOD → gui.game_control.maps_training_controller.IBattleSessionProvider.switchToPostmortem (Runtime class dictionary)
- gui.game_control.maps_training_controller.IBattleSessionProvider — DECLARES_METHOD → gui.game_control.maps_training_controller.IBattleSessionProvider.switchVehicle (Runtime class dictionary)
- gui.game_control.maps_training_controller.IBattleSessionProvider — DECLARES_METHOD → gui.game_control.maps_training_controller.IBattleSessionProvider.updateAvatarPrivateStats (Runtime class dictionary)
- gui.game_control.maps_training_controller.IBattleSessionProvider — DECLARES_METHOD → gui.game_control.maps_training_controller.IBattleSessionProvider.updateObservedVehicleData (Runtime class dictionary)
- gui.game_control.maps_training_controller.IBattleSessionProvider — DECLARES_METHOD → gui.game_control.maps_training_controller.IBattleSessionProvider.updateVehicleEffects (Runtime class dictionary)
- gui.game_control.maps_training_controller.IBattleSessionProvider — DECLARES_METHOD → gui.game_control.maps_training_controller.IBattleSessionProvider.updateVehicleQuickShellChanger (Runtime class dictionary)
- gui.game_control.maps_training_controller.IBattleSessionProvider — DECLARES_PROPERTY → gui.game_control.maps_training_controller.IBattleSessionProvider.arenaVisitor (Runtime property descriptor)
- gui.game_control.maps_training_controller.IBattleSessionProvider — DECLARES_PROPERTY → gui.game_control.maps_training_controller.IBattleSessionProvider.battleCache (Runtime property descriptor)
- gui.game_control.maps_training_controller.IBattleSessionProvider — DECLARES_PROPERTY → gui.game_control.maps_training_controller.IBattleSessionProvider.dynamic (Runtime property descriptor)
- gui.game_control.maps_training_controller.IBattleSessionProvider — DECLARES_PROPERTY → gui.game_control.maps_training_controller.IBattleSessionProvider.invitations (Runtime property descriptor)
- gui.game_control.maps_training_controller.IBattleSessionProvider — DECLARES_PROPERTY → gui.game_control.maps_training_controller.IBattleSessionProvider.isReplayPlaying (Runtime property descriptor)
- gui.game_control.maps_training_controller.IBattleSessionProvider — DECLARES_PROPERTY → gui.game_control.maps_training_controller.IBattleSessionProvider.shared (Runtime property descriptor)
- gui.game_control.maps_training_controller.IBattleSessionProvider — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.game_control.maps_training_controller.ICustomizationService — DECLARES_METHOD → gui.game_control.maps_training_controller.ICustomizationService.buyItems (Runtime class dictionary)
- gui.game_control.maps_training_controller.ICustomizationService — DECLARES_METHOD → gui.game_control.maps_training_controller.ICustomizationService.changeStyleProgressionLevelPreview (Runtime class dictionary)
- gui.game_control.maps_training_controller.ICustomizationService — DECLARES_METHOD → gui.game_control.maps_training_controller.ICustomizationService.closeCustomization (Runtime class dictionary)
- gui.game_control.maps_training_controller.ICustomizationService — DECLARES_METHOD → gui.game_control.maps_training_controller.ICustomizationService.createCtx (Runtime class dictionary)
- gui.game_control.maps_training_controller.ICustomizationService — DECLARES_METHOD → gui.game_control.maps_training_controller.ICustomizationService.destroyCtx (Runtime class dictionary)
- gui.game_control.maps_training_controller.ICustomizationService — DECLARES_METHOD → gui.game_control.maps_training_controller.ICustomizationService.fini (Runtime class dictionary)
- gui.game_control.maps_training_controller.ICustomizationService — DECLARES_METHOD → gui.game_control.maps_training_controller.ICustomizationService.getAnchorParams (Runtime class dictionary)
- gui.game_control.maps_training_controller.ICustomizationService — DECLARES_METHOD → gui.game_control.maps_training_controller.ICustomizationService.getCamouflages (Runtime class dictionary)
- gui.game_control.maps_training_controller.ICustomizationService — DECLARES_METHOD → gui.game_control.maps_training_controller.ICustomizationService.getCtx (Runtime class dictionary)
- gui.game_control.maps_training_controller.ICustomizationService — DECLARES_METHOD → gui.game_control.maps_training_controller.ICustomizationService.getCurrentOutfit (Runtime class dictionary)
- gui.game_control.maps_training_controller.ICustomizationService — DECLARES_METHOD → gui.game_control.maps_training_controller.ICustomizationService.getCurrentProgressionStyleLevel (Runtime class dictionary)
- gui.game_control.maps_training_controller.ICustomizationService — DECLARES_METHOD → gui.game_control.maps_training_controller.ICustomizationService.getCurrentStyle (Runtime class dictionary)
- gui.game_control.maps_training_controller.ICustomizationService — DECLARES_METHOD → gui.game_control.maps_training_controller.ICustomizationService.getCustomOutfit (Runtime class dictionary)
- gui.game_control.maps_training_controller.ICustomizationService — DECLARES_METHOD → gui.game_control.maps_training_controller.ICustomizationService.getEmptyOutfit (Runtime class dictionary)
- gui.game_control.maps_training_controller.ICustomizationService — DECLARES_METHOD → gui.game_control.maps_training_controller.ICustomizationService.getEmptyOutfitWithNationalEmblems (Runtime class dictionary)
- gui.game_control.maps_training_controller.ICustomizationService — DECLARES_METHOD → gui.game_control.maps_training_controller.ICustomizationService.getHightlighter (Runtime class dictionary)
- gui.game_control.maps_training_controller.ICustomizationService — DECLARES_METHOD → gui.game_control.maps_training_controller.ICustomizationService.getItemByCD (Runtime class dictionary)
- gui.game_control.maps_training_controller.ICustomizationService — DECLARES_METHOD → gui.game_control.maps_training_controller.ICustomizationService.getItemByID (Runtime class dictionary)
- gui.game_control.maps_training_controller.ICustomizationService — DECLARES_METHOD → gui.game_control.maps_training_controller.ICustomizationService.getItemCDByQuestID (Runtime class dictionary)
- gui.game_control.maps_training_controller.ICustomizationService — DECLARES_METHOD → gui.game_control.maps_training_controller.ICustomizationService.getItems (Runtime class dictionary)
- gui.game_control.maps_training_controller.ICustomizationService — DECLARES_METHOD → gui.game_control.maps_training_controller.ICustomizationService.getPaints (Runtime class dictionary)
- gui.game_control.maps_training_controller.ICustomizationService — DECLARES_METHOD → gui.game_control.maps_training_controller.ICustomizationService.getPointForRegionLeaderLine (Runtime class dictionary)
- gui.game_control.maps_training_controller.ICustomizationService — DECLARES_METHOD → gui.game_control.maps_training_controller.ICustomizationService.getQuestsForProgressionItem (Runtime class dictionary)
- gui.game_control.maps_training_controller.ICustomizationService — DECLARES_METHOD → gui.game_control.maps_training_controller.ICustomizationService.getSelectionMode (Runtime class dictionary)
- gui.game_control.maps_training_controller.ICustomizationService — DECLARES_METHOD → gui.game_control.maps_training_controller.ICustomizationService.getStyleItemByQuestID (Runtime class dictionary)
- gui.game_control.maps_training_controller.ICustomizationService — DECLARES_METHOD → gui.game_control.maps_training_controller.ICustomizationService.getStyles (Runtime class dictionary)
- gui.game_control.maps_training_controller.ICustomizationService — DECLARES_METHOD → gui.game_control.maps_training_controller.ICustomizationService.getTypedItemsByCDs (Runtime class dictionary)
- gui.game_control.maps_training_controller.ICustomizationService — DECLARES_METHOD → gui.game_control.maps_training_controller.ICustomizationService.highlightRegions (Runtime class dictionary)
- gui.game_control.maps_training_controller.ICustomizationService — DECLARES_METHOD → gui.game_control.maps_training_controller.ICustomizationService.init (Runtime class dictionary)
- gui.game_control.maps_training_controller.ICustomizationService — DECLARES_METHOD → gui.game_control.maps_training_controller.ICustomizationService.isProgressionQuests (Runtime class dictionary)
- gui.game_control.maps_training_controller.ICustomizationService — DECLARES_METHOD → gui.game_control.maps_training_controller.ICustomizationService.isRegionSelected (Runtime class dictionary)
- gui.game_control.maps_training_controller.ICustomizationService — DECLARES_METHOD → gui.game_control.maps_training_controller.ICustomizationService.isStyleInstalled (Runtime class dictionary)
- gui.game_control.maps_training_controller.ICustomizationService — DECLARES_METHOD → gui.game_control.maps_training_controller.ICustomizationService.removeAdditionalProgressionData (Runtime class dictionary)
- gui.game_control.maps_training_controller.ICustomizationService — DECLARES_METHOD → gui.game_control.maps_training_controller.ICustomizationService.resetHighlighting (Runtime class dictionary)
- gui.game_control.maps_training_controller.ICustomizationService — DECLARES_METHOD → gui.game_control.maps_training_controller.ICustomizationService.resumeHighlighter (Runtime class dictionary)
- gui.game_control.maps_training_controller.ICustomizationService — DECLARES_METHOD → gui.game_control.maps_training_controller.ICustomizationService.saveLastWrittenDataFromCtx (Runtime class dictionary)
- gui.game_control.maps_training_controller.ICustomizationService — DECLARES_METHOD → gui.game_control.maps_training_controller.ICustomizationService.selectRegions (Runtime class dictionary)
- gui.game_control.maps_training_controller.ICustomizationService — DECLARES_METHOD → gui.game_control.maps_training_controller.ICustomizationService.sellItem (Runtime class dictionary)
- gui.game_control.maps_training_controller.ICustomizationService — DECLARES_METHOD → gui.game_control.maps_training_controller.ICustomizationService.setDOFenabled (Runtime class dictionary)
- gui.game_control.maps_training_controller.ICustomizationService — DECLARES_METHOD → gui.game_control.maps_training_controller.ICustomizationService.setDOFparams (Runtime class dictionary)
- gui.game_control.maps_training_controller.ICustomizationService — DECLARES_METHOD → gui.game_control.maps_training_controller.ICustomizationService.setSelectHighlighting (Runtime class dictionary)
- gui.game_control.maps_training_controller.ICustomizationService — DECLARES_METHOD → gui.game_control.maps_training_controller.ICustomizationService.setSelectingRegionEnabled (Runtime class dictionary)
- gui.game_control.maps_training_controller.ICustomizationService — DECLARES_METHOD → gui.game_control.maps_training_controller.ICustomizationService.showCustomization (Runtime class dictionary)
- gui.game_control.maps_training_controller.ICustomizationService — DECLARES_METHOD → gui.game_control.maps_training_controller.ICustomizationService.startHighlighter (Runtime class dictionary)
- gui.game_control.maps_training_controller.ICustomizationService — DECLARES_METHOD → gui.game_control.maps_training_controller.ICustomizationService.stopHighlighter (Runtime class dictionary)
- gui.game_control.maps_training_controller.ICustomizationService — DECLARES_METHOD → gui.game_control.maps_training_controller.ICustomizationService.suspendHighlighter (Runtime class dictionary)
- gui.game_control.maps_training_controller.ICustomizationService — DECLARES_METHOD → gui.game_control.maps_training_controller.ICustomizationService.tryOnOutfit (Runtime class dictionary)
- gui.game_control.maps_training_controller.ICustomizationService — DECLARES_PROPERTY → gui.game_control.maps_training_controller.ICustomizationService.isOver3dScene (Runtime property descriptor)
- gui.game_control.maps_training_controller.ICustomizationService — DECLARES_PROPERTY → gui.game_control.maps_training_controller.ICustomizationService.lastAppliedSeason (Runtime property descriptor)
- gui.game_control.maps_training_controller.ICustomizationService — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.game_control.maps_training_controller.IGlobalListener — DECLARES_METHOD → gui.game_control.maps_training_controller.IGlobalListener.onPrbEntitySwitched (Runtime class dictionary)
- gui.game_control.maps_training_controller.IGlobalListener — DECLARES_METHOD → gui.game_control.maps_training_controller.IGlobalListener.onPrbEntitySwitching (Runtime class dictionary)
- gui.game_control.maps_training_controller.IGlobalListener — DECLARES_METHOD → gui.game_control.maps_training_controller.IGlobalListener.startGlobalListening (Runtime class dictionary)
- gui.game_control.maps_training_controller.IGlobalListener — DECLARES_METHOD → gui.game_control.maps_training_controller.IGlobalListener.stopGlobalListening (Runtime class dictionary)
- gui.game_control.maps_training_controller.IGlobalListener — INHERITS → gui.prb_control.entities.base.legacy.listener.ILegacyListener (Runtime class __bases__)
- gui.game_control.maps_training_controller.IGlobalListener — INHERITS → gui.prb_control.entities.base.listener.IPrbListener (Runtime class __bases__)
- gui.game_control.maps_training_controller.IGlobalListener — INHERITS → gui.prb_control.entities.base.pre_queue.listener.IPreQueueListener (Runtime class __bases__)
- gui.game_control.maps_training_controller.IGlobalListener — INHERITS → gui.prb_control.entities.base.unit.listener.IStrongholdListener (Runtime class __bases__)
- gui.game_control.maps_training_controller.IGlobalListener — INHERITS → gui.prb_control.entities.base.unit.listener.IUnitListener (Runtime class __bases__)
- gui.game_control.maps_training_controller.IItemsCache — DECLARES_METHOD → gui.game_control.maps_training_controller.IItemsCache.fini (Runtime class dictionary)
- gui.game_control.maps_training_controller.IItemsCache — DECLARES_METHOD → gui.game_control.maps_training_controller.IItemsCache.init (Runtime class dictionary)
- gui.game_control.maps_training_controller.IItemsCache — DECLARES_METHOD → gui.game_control.maps_training_controller.IItemsCache.onDisconnected (Runtime class dictionary)
- gui.game_control.maps_training_controller.IItemsCache — DECLARES_METHOD → gui.game_control.maps_training_controller.IItemsCache.update (Runtime class dictionary)
- gui.game_control.maps_training_controller.IItemsCache — DECLARES_PROPERTY → gui.game_control.maps_training_controller.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- gui.game_control.maps_training_controller.IItemsCache — DECLARES_PROPERTY → gui.game_control.maps_training_controller.IItemsCache.items (Runtime property descriptor)
- gui.game_control.maps_training_controller.IItemsCache — DECLARES_PROPERTY → gui.game_control.maps_training_controller.IItemsCache.waitForSync (Runtime property descriptor)
- gui.game_control.maps_training_controller.IItemsCache — INHERITS → skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- gui.game_control.maps_training_controller.ILobbyContext — DECLARES_METHOD → gui.game_control.maps_training_controller.ILobbyContext.addFightButtonConfirmator (Runtime class dictionary)
- gui.game_control.maps_training_controller.ILobbyContext — DECLARES_METHOD → gui.game_control.maps_training_controller.ILobbyContext.addHeaderNavigationConfirmator (Runtime class dictionary)
- gui.game_control.maps_training_controller.ILobbyContext — DECLARES_METHOD → gui.game_control.maps_training_controller.ILobbyContext.addPlatoonCreationConfirmator (Runtime class dictionary)
- gui.game_control.maps_training_controller.ILobbyContext — DECLARES_METHOD → gui.game_control.maps_training_controller.ILobbyContext.clear (Runtime class dictionary)
- gui.game_control.maps_training_controller.ILobbyContext — DECLARES_METHOD → gui.game_control.maps_training_controller.ILobbyContext.deleteFightButtonConfirmator (Runtime class dictionary)
- gui.game_control.maps_training_controller.ILobbyContext — DECLARES_METHOD → gui.game_control.maps_training_controller.ILobbyContext.deleteHeaderNavigationConfirmator (Runtime class dictionary)
- gui.game_control.maps_training_controller.ILobbyContext — DECLARES_METHOD → gui.game_control.maps_training_controller.ILobbyContext.deletePlatoonCreationConfirmator (Runtime class dictionary)
- gui.game_control.maps_training_controller.ILobbyContext — DECLARES_METHOD → gui.game_control.maps_training_controller.ILobbyContext.getArenaUniqueIDByClientID (Runtime class dictionary)
- gui.game_control.maps_training_controller.ILobbyContext — DECLARES_METHOD → gui.game_control.maps_training_controller.ILobbyContext.getBattlesCount (Runtime class dictionary)
- gui.game_control.maps_training_controller.ILobbyContext — DECLARES_METHOD → gui.game_control.maps_training_controller.ILobbyContext.getClanAbbrev (Runtime class dictionary)
- gui.game_control.maps_training_controller.ILobbyContext — DECLARES_METHOD → gui.game_control.maps_training_controller.ILobbyContext.getClientIDByArenaUniqueID (Runtime class dictionary)
- gui.game_control.maps_training_controller.ILobbyContext — DECLARES_METHOD → gui.game_control.maps_training_controller.ILobbyContext.getCredentials (Runtime class dictionary)
- gui.game_control.maps_training_controller.ILobbyContext — DECLARES_METHOD → gui.game_control.maps_training_controller.ILobbyContext.getGuiCtx (Runtime class dictionary)
- gui.game_control.maps_training_controller.ILobbyContext — DECLARES_METHOD → gui.game_control.maps_training_controller.ILobbyContext.getPeripheryName (Runtime class dictionary)
- gui.game_control.maps_training_controller.ILobbyContext — DECLARES_METHOD → gui.game_control.maps_training_controller.ILobbyContext.getPlayerFullName (Runtime class dictionary)
- gui.game_control.maps_training_controller.ILobbyContext — DECLARES_METHOD → gui.game_control.maps_training_controller.ILobbyContext.getRegionCode (Runtime class dictionary)
- gui.game_control.maps_training_controller.ILobbyContext — DECLARES_METHOD → gui.game_control.maps_training_controller.ILobbyContext.getServerSettings (Runtime class dictionary)
- gui.game_control.maps_training_controller.ILobbyContext — DECLARES_METHOD → gui.game_control.maps_training_controller.ILobbyContext.isAccountComplete (Runtime class dictionary)
- gui.game_control.maps_training_controller.ILobbyContext — DECLARES_METHOD → gui.game_control.maps_training_controller.ILobbyContext.isAnotherPeriphery (Runtime class dictionary)
- gui.game_control.maps_training_controller.ILobbyContext — DECLARES_METHOD → gui.game_control.maps_training_controller.ILobbyContext.isFightButtonPressPossible (Runtime class dictionary)
- gui.game_control.maps_training_controller.ILobbyContext — DECLARES_METHOD → gui.game_control.maps_training_controller.ILobbyContext.isHeaderNavigationPossible (Runtime class dictionary)
- gui.game_control.maps_training_controller.ILobbyContext — DECLARES_METHOD → gui.game_control.maps_training_controller.ILobbyContext.isPeripheryAvailable (Runtime class dictionary)
- gui.game_control.maps_training_controller.ILobbyContext — DECLARES_METHOD → gui.game_control.maps_training_controller.ILobbyContext.isPlatoonCreationPossible (Runtime class dictionary)
- gui.game_control.maps_training_controller.ILobbyContext — DECLARES_METHOD → gui.game_control.maps_training_controller.ILobbyContext.onAccountBecomePlayer (Runtime class dictionary)
- gui.game_control.maps_training_controller.ILobbyContext — DECLARES_METHOD → gui.game_control.maps_training_controller.ILobbyContext.onAccountShowGUI (Runtime class dictionary)
- gui.game_control.maps_training_controller.ILobbyContext — DECLARES_METHOD → gui.game_control.maps_training_controller.ILobbyContext.setAccountComplete (Runtime class dictionary)
- gui.game_control.maps_training_controller.ILobbyContext — DECLARES_METHOD → gui.game_control.maps_training_controller.ILobbyContext.setCredentials (Runtime class dictionary)
- gui.game_control.maps_training_controller.ILobbyContext — DECLARES_METHOD → gui.game_control.maps_training_controller.ILobbyContext.setServerSettings (Runtime class dictionary)
- gui.game_control.maps_training_controller.ILobbyContext — DECLARES_METHOD → gui.game_control.maps_training_controller.ILobbyContext.update (Runtime class dictionary)
- gui.game_control.maps_training_controller.ILobbyContext — DECLARES_METHOD → gui.game_control.maps_training_controller.ILobbyContext.updateBattlesCount (Runtime class dictionary)
- gui.game_control.maps_training_controller.ILobbyContext — DECLARES_METHOD → gui.game_control.maps_training_controller.ILobbyContext.updateGuiCtx (Runtime class dictionary)
- gui.game_control.maps_training_controller.ILobbyContext — DECLARES_PROPERTY → gui.game_control.maps_training_controller.ILobbyContext.collectUiStats (Runtime property descriptor)
- gui.game_control.maps_training_controller.ILobbyContext — DECLARES_PROPERTY → gui.game_control.maps_training_controller.ILobbyContext.needLogUXEvents (Runtime property descriptor)
- gui.game_control.maps_training_controller.ILobbyContext — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.game_control.maps_training_controller.IMapsTrainingController — DECLARES_METHOD → gui.game_control.maps_training_controller.IMapsTrainingController.getConfig (Runtime class dictionary)
- gui.game_control.maps_training_controller.IMapsTrainingController — DECLARES_METHOD → gui.game_control.maps_training_controller.IMapsTrainingController.getPageCtx (Runtime class dictionary)
- gui.game_control.maps_training_controller.IMapsTrainingController — DECLARES_METHOD → gui.game_control.maps_training_controller.IMapsTrainingController.getSelectedMap (Runtime class dictionary)
- gui.game_control.maps_training_controller.IMapsTrainingController — DECLARES_METHOD → gui.game_control.maps_training_controller.IMapsTrainingController.getSelectedTeam (Runtime class dictionary)
- gui.game_control.maps_training_controller.IMapsTrainingController — DECLARES_METHOD → gui.game_control.maps_training_controller.IMapsTrainingController.getSelectedVehicle (Runtime class dictionary)
- gui.game_control.maps_training_controller.IMapsTrainingController — DECLARES_METHOD → gui.game_control.maps_training_controller.IMapsTrainingController.isValid (Runtime class dictionary)
- gui.game_control.maps_training_controller.IMapsTrainingController — DECLARES_METHOD → gui.game_control.maps_training_controller.IMapsTrainingController.onEnter (Runtime class dictionary)
- gui.game_control.maps_training_controller.IMapsTrainingController — DECLARES_METHOD → gui.game_control.maps_training_controller.IMapsTrainingController.onExit (Runtime class dictionary)
- gui.game_control.maps_training_controller.IMapsTrainingController — DECLARES_METHOD → gui.game_control.maps_training_controller.IMapsTrainingController.requestInitialDataFromServer (Runtime class dictionary)
- gui.game_control.maps_training_controller.IMapsTrainingController — DECLARES_METHOD → gui.game_control.maps_training_controller.IMapsTrainingController.reset (Runtime class dictionary)
- gui.game_control.maps_training_controller.IMapsTrainingController — DECLARES_METHOD → gui.game_control.maps_training_controller.IMapsTrainingController.selectMapsTrainingMode (Runtime class dictionary)
- gui.game_control.maps_training_controller.IMapsTrainingController — DECLARES_METHOD → gui.game_control.maps_training_controller.IMapsTrainingController.selectRandomMode (Runtime class dictionary)
- gui.game_control.maps_training_controller.IMapsTrainingController — DECLARES_METHOD → gui.game_control.maps_training_controller.IMapsTrainingController.setExitSoundState (Runtime class dictionary)
- gui.game_control.maps_training_controller.IMapsTrainingController — DECLARES_METHOD → gui.game_control.maps_training_controller.IMapsTrainingController.setSelectedMap (Runtime class dictionary)
- gui.game_control.maps_training_controller.IMapsTrainingController — DECLARES_METHOD → gui.game_control.maps_training_controller.IMapsTrainingController.setSelectedTeam (Runtime class dictionary)
- gui.game_control.maps_training_controller.IMapsTrainingController — DECLARES_METHOD → gui.game_control.maps_training_controller.IMapsTrainingController.setSelectedVehicle (Runtime class dictionary)
- gui.game_control.maps_training_controller.IMapsTrainingController — DECLARES_METHOD → gui.game_control.maps_training_controller.IMapsTrainingController.showMapsTrainingQueue (Runtime class dictionary)
- gui.game_control.maps_training_controller.IMapsTrainingController — DECLARES_METHOD → gui.game_control.maps_training_controller.IMapsTrainingController.updateSelectedVehicle (Runtime class dictionary)
- gui.game_control.maps_training_controller.IMapsTrainingController — DECLARES_PROPERTY → gui.game_control.maps_training_controller.IMapsTrainingController.isMapsTrainingEnabled (Runtime property descriptor)
- gui.game_control.maps_training_controller.IMapsTrainingController — DECLARES_PROPERTY → gui.game_control.maps_training_controller.IMapsTrainingController.isMapsTrainingPrbActive (Runtime property descriptor)
- gui.game_control.maps_training_controller.IMapsTrainingController — DECLARES_PROPERTY → gui.game_control.maps_training_controller.IMapsTrainingController.preferences (Runtime property descriptor)
- gui.game_control.maps_training_controller.IMapsTrainingController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.game_control.maps_training_controller.MapsTrainingClientSettings — DECLARES_METHOD → gui.game_control.maps_training_controller.MapsTrainingClientSettings.load (Runtime class dictionary)
- gui.game_control.maps_training_controller.MapsTrainingClientSettings — DECLARES_METHOD → gui.game_control.maps_training_controller.MapsTrainingClientSettings.resetSessionFilters (Runtime class dictionary)
- gui.game_control.maps_training_controller.MapsTrainingClientSettings — DECLARES_METHOD → gui.game_control.maps_training_controller.MapsTrainingClientSettings.save (Runtime class dictionary)
- gui.game_control.maps_training_controller.MapsTrainingClientSettings — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.game_control.maps_training_controller.MapsTrainingController — DECLARES_METHOD → gui.game_control.maps_training_controller.MapsTrainingController._MapsTrainingController__clear (Runtime class dictionary)
- gui.game_control.maps_training_controller.MapsTrainingController — DECLARES_METHOD → gui.game_control.maps_training_controller.MapsTrainingController._MapsTrainingController__onC11nVisibilityChanged (Runtime class dictionary)
- gui.game_control.maps_training_controller.MapsTrainingController — DECLARES_METHOD → gui.game_control.maps_training_controller.MapsTrainingController._MapsTrainingController__onSelectVehicleInHangar (Runtime class dictionary)
- gui.game_control.maps_training_controller.MapsTrainingController — DECLARES_METHOD → gui.game_control.maps_training_controller.MapsTrainingController._MapsTrainingController__onServerSettingChanged (Runtime class dictionary)
- gui.game_control.maps_training_controller.MapsTrainingController — DECLARES_METHOD → gui.game_control.maps_training_controller.MapsTrainingController._MapsTrainingController__parseConfiguration (Runtime class dictionary)
- gui.game_control.maps_training_controller.MapsTrainingController — DECLARES_METHOD → gui.game_control.maps_training_controller.MapsTrainingController._MapsTrainingController__processConfiguration (Runtime class dictionary)
- gui.game_control.maps_training_controller.MapsTrainingController — DECLARES_METHOD → gui.game_control.maps_training_controller.MapsTrainingController._MapsTrainingController__restoreConfigFromReplay (Runtime class dictionary)
- gui.game_control.maps_training_controller.MapsTrainingController — DECLARES_METHOD → gui.game_control.maps_training_controller.MapsTrainingController._hideVehicle (Runtime class dictionary)
- gui.game_control.maps_training_controller.MapsTrainingController — DECLARES_METHOD → gui.game_control.maps_training_controller.MapsTrainingController._showVehicle (Runtime class dictionary)
- gui.game_control.maps_training_controller.MapsTrainingController — DECLARES_METHOD → gui.game_control.maps_training_controller.MapsTrainingController.fini (Runtime class dictionary)
- gui.game_control.maps_training_controller.MapsTrainingController — DECLARES_METHOD → gui.game_control.maps_training_controller.MapsTrainingController.getConfig (Runtime class dictionary)
- gui.game_control.maps_training_controller.MapsTrainingController — DECLARES_METHOD → gui.game_control.maps_training_controller.MapsTrainingController.getPageCtx (Runtime class dictionary)
- gui.game_control.maps_training_controller.MapsTrainingController — DECLARES_METHOD → gui.game_control.maps_training_controller.MapsTrainingController.getSelectedMap (Runtime class dictionary)
- gui.game_control.maps_training_controller.MapsTrainingController — DECLARES_METHOD → gui.game_control.maps_training_controller.MapsTrainingController.getSelectedTeam (Runtime class dictionary)
- gui.game_control.maps_training_controller.MapsTrainingController — DECLARES_METHOD → gui.game_control.maps_training_controller.MapsTrainingController.getSelectedVehicle (Runtime class dictionary)
- gui.game_control.maps_training_controller.MapsTrainingController — DECLARES_METHOD → gui.game_control.maps_training_controller.MapsTrainingController.ifEnabled (Runtime class dictionary)
- gui.game_control.maps_training_controller.MapsTrainingController — DECLARES_METHOD → gui.game_control.maps_training_controller.MapsTrainingController.ifMapsTrainingPrbActive (Runtime class dictionary)
- gui.game_control.maps_training_controller.MapsTrainingController — DECLARES_METHOD → gui.game_control.maps_training_controller.MapsTrainingController.init (Runtime class dictionary)
- gui.game_control.maps_training_controller.MapsTrainingController — DECLARES_METHOD → gui.game_control.maps_training_controller.MapsTrainingController.isValid (Runtime class dictionary)
- gui.game_control.maps_training_controller.MapsTrainingController — DECLARES_METHOD → gui.game_control.maps_training_controller.MapsTrainingController.onAccountBecomeNonPlayer (Runtime class dictionary)
- gui.game_control.maps_training_controller.MapsTrainingController — DECLARES_METHOD → gui.game_control.maps_training_controller.MapsTrainingController.onAvatarBecomePlayer (Runtime class dictionary)
- gui.game_control.maps_training_controller.MapsTrainingController — DECLARES_METHOD → gui.game_control.maps_training_controller.MapsTrainingController.onDisconnected (Runtime class dictionary)
- gui.game_control.maps_training_controller.MapsTrainingController — DECLARES_METHOD → gui.game_control.maps_training_controller.MapsTrainingController.onEnter (Runtime class dictionary)
- gui.game_control.maps_training_controller.MapsTrainingController — DECLARES_METHOD → gui.game_control.maps_training_controller.MapsTrainingController.onExit (Runtime class dictionary)
- gui.game_control.maps_training_controller.MapsTrainingController — DECLARES_METHOD → gui.game_control.maps_training_controller.MapsTrainingController.onLobbyInited (Runtime class dictionary)
- gui.game_control.maps_training_controller.MapsTrainingController — DECLARES_METHOD → gui.game_control.maps_training_controller.MapsTrainingController.requestInitialDataFromServer (Runtime class dictionary)
- gui.game_control.maps_training_controller.MapsTrainingController — DECLARES_METHOD → gui.game_control.maps_training_controller.MapsTrainingController.reset (Runtime class dictionary)
- gui.game_control.maps_training_controller.MapsTrainingController — DECLARES_METHOD → gui.game_control.maps_training_controller.MapsTrainingController.selectMapsTrainingMode (Runtime class dictionary)
- gui.game_control.maps_training_controller.MapsTrainingController — DECLARES_METHOD → gui.game_control.maps_training_controller.MapsTrainingController.selectRandomMode (Runtime class dictionary)
- gui.game_control.maps_training_controller.MapsTrainingController — DECLARES_METHOD → gui.game_control.maps_training_controller.MapsTrainingController.setExitSoundState (Runtime class dictionary)
- gui.game_control.maps_training_controller.MapsTrainingController — DECLARES_METHOD → gui.game_control.maps_training_controller.MapsTrainingController.setSelectedMap (Runtime class dictionary)
- gui.game_control.maps_training_controller.MapsTrainingController — DECLARES_METHOD → gui.game_control.maps_training_controller.MapsTrainingController.setSelectedTeam (Runtime class dictionary)
- gui.game_control.maps_training_controller.MapsTrainingController — DECLARES_METHOD → gui.game_control.maps_training_controller.MapsTrainingController.setSelectedVehicle (Runtime class dictionary)
- gui.game_control.maps_training_controller.MapsTrainingController — DECLARES_METHOD → gui.game_control.maps_training_controller.MapsTrainingController.showMapsTrainingQueue (Runtime class dictionary)
- gui.game_control.maps_training_controller.MapsTrainingController — DECLARES_METHOD → gui.game_control.maps_training_controller.MapsTrainingController.updateSelectedVehicle (Runtime class dictionary)
- gui.game_control.maps_training_controller.MapsTrainingController — DECLARES_PROPERTY → gui.game_control.maps_training_controller.MapsTrainingController.isMapsTrainingEnabled (Runtime property descriptor)
- gui.game_control.maps_training_controller.MapsTrainingController — DECLARES_PROPERTY → gui.game_control.maps_training_controller.MapsTrainingController.isMapsTrainingPrbActive (Runtime property descriptor)
- gui.game_control.maps_training_controller.MapsTrainingController — DECLARES_PROPERTY → gui.game_control.maps_training_controller.MapsTrainingController.preferences (Runtime property descriptor)
- gui.game_control.maps_training_controller.MapsTrainingController — INHERITS → gui.prb_control.entities.listener.IGlobalListener (Runtime class __bases__)
- gui.game_control.maps_training_controller.MapsTrainingController — INHERITS → skeletons.gui.game_control.IMapsTrainingController (Runtime class __bases__)
- gui.game_control.maps_training_controller.MapsTrainingSound — DECLARES_METHOD → gui.game_control.maps_training_controller.MapsTrainingSound.onSelectedMap (Runtime class dictionary)
- gui.game_control.maps_training_controller.MapsTrainingSound — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.game_control.maps_training_controller.PREBATTLE_ACTION_NAME — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.game_control.maps_training_controller.PrbAction — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.game_control.maps_training_controller.partial — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.game_control.maps_training_controller — EXPOSES_RUNTIME_INSTANCE → BattleReplay.BattleReplay (Instance found in module global namespace)
- gui.game_control.maps_training_controller — EXPOSES_RUNTIME_INSTANCE → CurrentVehicle._CurrentPreviewVehicle (Instance found in module global namespace)
- gui.game_control.maps_training_controller — IMPORTS → ArenaType (Runtime module namespace reference)
- gui.game_control.maps_training_controller — IMPORTS → BigWorld (Runtime module namespace reference)
- gui.game_control.maps_training_controller — IMPORTS → Event (Runtime module namespace reference)
- gui.game_control.maps_training_controller — IMPORTS → adisp (Runtime module namespace reference)
- gui.game_control.maps_training_controller — IMPORTS → gui.shared.event_dispatcher (Runtime module namespace reference)
- gui.game_control.maps_training_controller — IMPORTS → gui.shared.events (Runtime module namespace reference)
- gui.game_control.maps_training_controller — IMPORTS → helpers.dependency (Runtime module namespace reference)
- gui.game_control.maps_training_controller — IMPORTS → items.vehicles (Runtime module namespace reference)
- gui.game_control.maps_training_controller — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-12T22:45:50Z | runtime_introspection | Read-only REPL inventory: 217 symbols and 222 relationships.
- 2026-12-13T12:20:05Z | runtime_introspection | Read-only REPL inventory: 217 symbols and 222 relationships.
