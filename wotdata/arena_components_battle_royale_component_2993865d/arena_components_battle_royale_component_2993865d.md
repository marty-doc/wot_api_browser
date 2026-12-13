# arena_components.battle_royale_component runtime API

- Module: arena_components.battle_royale_component
- Status: runtime_inspected
- Last researched (UTC): 2026-12-12T22:37:29Z
- Symbols: 88
- Resources: 0

## Runtime symbols

### arena_components.battle_royale_component

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 16, 
  "attribute_names": [
    "ARENA_BONUS_TYPE", 
    "BattleRoyaleComponent", 
    "BigWorld", 
    "ClientArenaComponent", 
    "Event", 
    "IBattleRoyaleController", 
    "IBattleSessionProvider", 
    "LOG_DEBUG_DEV", 
    "absolute_import", 
    "dependency"
  ]
}

### arena_components.battle_royale_component.ARENA_BONUS_TYPE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 58, 
  "attribute_names": [
    "BATTLE_ROYALE_RANGE", 
    "BATTLE_ROYALE_REGULAR_RANGE", 
    "BATTLE_ROYALE_SOLO", 
    "BATTLE_ROYALE_SQUAD", 
    "BATTLE_ROYALE_SQUAD_RANGE", 
    "BATTLE_ROYALE_TRN_SOLO", 
    "BATTLE_ROYALE_TRN_SQUAD", 
    "BOB", 
    "CLAN", 
    "COMP7", 
    "COMP7_LIGHT", 
    "CYBERSPORT", 
    "EPIC_BATTLE", 
    "EPIC_BATTLE_TRAINING", 
    "EPIC_RANDOM", 
    "EPIC_RANDOM_TRAINING", 
    "EVENT_BATTLES", 
    "EVENT_BATTLES_2", 
    "EVENT_RANDOM", 
    "EXTERNAL_RANGE", 
    "FALLOUT_CLASSIC", 
    "FALLOUT_MULTITEAM", 
    "FALLOUT_RANGE", 
    "FORT_BATTLE_2", 
    "FUN_RANDOM", 
    "GLOBAL_MAP", 
    "GRINCH", 
    "LAST_STAND", 
    "LAST_STAND_HARD", 
    "LAST_STAND_MEDIUM", 
    "MAPBOX", 
    "MAPS_TRAINING", 
    "RANDOM_NP2", 
    "RANDOM_RANGE", 
    "RANGE", 
    "RANKED", 
    "REGULAR", 
    "RTS", 
    "RTS_1x1", 
    "RTS_BATTLES", 
    "RTS_BOOTCAMP", 
    "RTS_RANGE", 
    "SORTIE_2", 
    "STORY_MODE_ONBOARDING", 
    "STORY_MODE_REGULAR", 
    "TOURNAMENT", 
    "TOURNAMENT_CLAN", 
    "TOURNAMENT_COMP7", 
    "TOURNAMENT_EVENT", 
    "TOURNAMENT_RANGE", 
    "TOURNAMENT_REGULAR", 
    "TRAINING", 
    "TRAINING_COMP7", 
    "UNKNOWN", 
    "WEEKEND_BRAWL", 
    "WINBACK"
  ], 
  "bases": []
}

### arena_components.battle_royale_component.BattleRoyaleComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "_BattleRoyaleComponent__battleRoyaleController", 
    "_BattleRoyaleComponent__sessionProvider", 
    "dailyBonusFactor", 
    "defeatedTeams", 
    "place", 
    "setBattleRoyalePlace", 
    "setDefeatedTeams"
  ], 
  "bases": [
    "arena_component_system.client_arena_component_system.ClientArenaComponent"
  ]
}

### arena_components.battle_royale_component.BattleRoyaleComponent.dailyBonusFactor

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "arena_components.battle_royale_component.BattleRoyaleComponent"
}

### arena_components.battle_royale_component.BattleRoyaleComponent.defeatedTeams

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "arena_components.battle_royale_component.BattleRoyaleComponent"
}

### arena_components.battle_royale_component.BattleRoyaleComponent.place

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "arena_components.battle_royale_component.BattleRoyaleComponent"
}

### arena_components.battle_royale_component.BattleRoyaleComponent.setBattleRoyalePlace

- Kind: method
- Signature: (self, place)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "arena_components.battle_royale_component.BattleRoyaleComponent"
}

### arena_components.battle_royale_component.BattleRoyaleComponent.setDefeatedTeams

- Kind: method
- Signature: (self, defeatedTeams)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "arena_components.battle_royale_component.BattleRoyaleComponent"
}

### arena_components.battle_royale_component.ClientArenaComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "addSyncDataCallback", 
    "destroy", 
    "getSyncDataObjectData", 
    "removeSyncDataCallback", 
    "update"
  ], 
  "bases": [
    "components_base.component.Component"
  ]
}

### arena_components.battle_royale_component.ClientArenaComponent.addSyncDataCallback

- Kind: method
- Signature: (self, syncDataObjectType, key, handler)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "arena_components.battle_royale_component.ClientArenaComponent"
}

### arena_components.battle_royale_component.ClientArenaComponent.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "arena_components.battle_royale_component.ClientArenaComponent"
}

### arena_components.battle_royale_component.ClientArenaComponent.getSyncDataObjectData

- Kind: method
- Signature: (self, syncDataObjectType, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "arena_components.battle_royale_component.ClientArenaComponent"
}

### arena_components.battle_royale_component.ClientArenaComponent.removeSyncDataCallback

- Kind: method
- Signature: (self, syncDataObjectType, key, handler)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "arena_components.battle_royale_component.ClientArenaComponent"
}

### arena_components.battle_royale_component.ClientArenaComponent.update

- Kind: method
- Signature: (self, updateType, argStr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "arena_components.battle_royale_component.ClientArenaComponent"
}

### arena_components.battle_royale_component.IBattleRoyaleController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 47, 
  "attribute_names": [
    "TOKEN_QUEST_ID", 
    "fightClick", 
    "getBRCoinBalance", 
    "getBrCommanderSkills", 
    "getCurrentSubModeID", 
    "getEndTime", 
    "getModeState", 
    "getPerformanceGroup", 
    "getProgressionPointsTableData", 
    "getQuests", 
    "getSTPCoinBalance", 
    "getStartTime", 
    "getStats", 
    "getStpCoinsPerPlace", 
    "getTimeLeftTillCycleEnd", 
    "getTournamentBannerData", 
    "getVehicleEquipment", 
    "getVehicleShells", 
    "hasDailyBonus", 
    "isActive", 
    "isBattlePassAvailable", 
    "isBattleRoyaleMode", 
    "isDailyQuestsRefreshAvailable", 
    "isEnabled", 
    "isGeneralHangarEntryPoint", 
    "isInBattleRoyaleSquad", 
    "isInRandomSquadSubMode", 
    "isStPatrick", 
    "isTournamentBannerEnabled", 
    "onBalanceUpdated", 
    "onEntryPointUpdated", 
    "onPrimeTimeStatusUpdated", 
    "onStatusTick", 
    "onSubModeUpdated", 
    "onTournamentBannerStateChanged", 
    "onUpdated", 
    "onWidgetUpdate", 
    "openInfoPageWindow", 
    "selectRandomBattle", 
    "selectRoyaleBattle", 
    "selectSubModeBattle", 
    "setCurrentSubModeID", 
    "setDefaultHangarEntryPoint", 
    "showIntroVideo", 
    "showIntroWindow"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController", 
    "skeletons.gui.game_control.ISeasonProvider"
  ]
}

### arena_components.battle_royale_component.IBattleRoyaleController.fightClick

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "arena_components.battle_royale_component.IBattleRoyaleController"
}

### arena_components.battle_royale_component.IBattleRoyaleController.getBRCoinBalance

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "arena_components.battle_royale_component.IBattleRoyaleController"
}

### arena_components.battle_royale_component.IBattleRoyaleController.getBrCommanderSkills

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "arena_components.battle_royale_component.IBattleRoyaleController"
}

### arena_components.battle_royale_component.IBattleRoyaleController.getCurrentSubModeID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "arena_components.battle_royale_component.IBattleRoyaleController"
}

### arena_components.battle_royale_component.IBattleRoyaleController.getEndTime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "arena_components.battle_royale_component.IBattleRoyaleController"
}

### arena_components.battle_royale_component.IBattleRoyaleController.getModeState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "arena_components.battle_royale_component.IBattleRoyaleController"
}

### arena_components.battle_royale_component.IBattleRoyaleController.getPerformanceGroup

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "arena_components.battle_royale_component.IBattleRoyaleController"
}

### arena_components.battle_royale_component.IBattleRoyaleController.getProgressionPointsTableData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "arena_components.battle_royale_component.IBattleRoyaleController"
}

### arena_components.battle_royale_component.IBattleRoyaleController.getQuests

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "arena_components.battle_royale_component.IBattleRoyaleController"
}

### arena_components.battle_royale_component.IBattleRoyaleController.getSTPCoinBalance

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "arena_components.battle_royale_component.IBattleRoyaleController"
}

### arena_components.battle_royale_component.IBattleRoyaleController.getStartTime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "arena_components.battle_royale_component.IBattleRoyaleController"
}

### arena_components.battle_royale_component.IBattleRoyaleController.getStats

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "arena_components.battle_royale_component.IBattleRoyaleController"
}

### arena_components.battle_royale_component.IBattleRoyaleController.getStpCoinsPerPlace

- Kind: method
- Signature: (self, place)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "arena_components.battle_royale_component.IBattleRoyaleController"
}

### arena_components.battle_royale_component.IBattleRoyaleController.getTimeLeftTillCycleEnd

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "arena_components.battle_royale_component.IBattleRoyaleController"
}

### arena_components.battle_royale_component.IBattleRoyaleController.getTournamentBannerData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "arena_components.battle_royale_component.IBattleRoyaleController"
}

### arena_components.battle_royale_component.IBattleRoyaleController.getVehicleEquipment

- Kind: method
- Signature: (self, vehicleName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "arena_components.battle_royale_component.IBattleRoyaleController"
}

### arena_components.battle_royale_component.IBattleRoyaleController.getVehicleShells

- Kind: method
- Signature: (self, vehicleName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "arena_components.battle_royale_component.IBattleRoyaleController"
}

### arena_components.battle_royale_component.IBattleRoyaleController.hasDailyBonus

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "arena_components.battle_royale_component.IBattleRoyaleController"
}

### arena_components.battle_royale_component.IBattleRoyaleController.isActive

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "arena_components.battle_royale_component.IBattleRoyaleController"
}

### arena_components.battle_royale_component.IBattleRoyaleController.isBattlePassAvailable

- Kind: method
- Signature: (self, bonusType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "arena_components.battle_royale_component.IBattleRoyaleController"
}

### arena_components.battle_royale_component.IBattleRoyaleController.isBattleRoyaleMode

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "arena_components.battle_royale_component.IBattleRoyaleController"
}

### arena_components.battle_royale_component.IBattleRoyaleController.isDailyQuestsRefreshAvailable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "arena_components.battle_royale_component.IBattleRoyaleController"
}

### arena_components.battle_royale_component.IBattleRoyaleController.isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "arena_components.battle_royale_component.IBattleRoyaleController"
}

### arena_components.battle_royale_component.IBattleRoyaleController.isGeneralHangarEntryPoint

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "arena_components.battle_royale_component.IBattleRoyaleController"
}

### arena_components.battle_royale_component.IBattleRoyaleController.isInBattleRoyaleSquad

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "arena_components.battle_royale_component.IBattleRoyaleController"
}

### arena_components.battle_royale_component.IBattleRoyaleController.isInRandomSquadSubMode

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "arena_components.battle_royale_component.IBattleRoyaleController"
}

### arena_components.battle_royale_component.IBattleRoyaleController.isStPatrick

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "arena_components.battle_royale_component.IBattleRoyaleController"
}

### arena_components.battle_royale_component.IBattleRoyaleController.isTournamentBannerEnabled

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "arena_components.battle_royale_component.IBattleRoyaleController"
}

### arena_components.battle_royale_component.IBattleRoyaleController.openInfoPageWindow

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "arena_components.battle_royale_component.IBattleRoyaleController"
}

### arena_components.battle_royale_component.IBattleRoyaleController.selectRandomBattle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "arena_components.battle_royale_component.IBattleRoyaleController"
}

### arena_components.battle_royale_component.IBattleRoyaleController.selectRoyaleBattle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "arena_components.battle_royale_component.IBattleRoyaleController"
}

### arena_components.battle_royale_component.IBattleRoyaleController.selectSubModeBattle

- Kind: method
- Signature: (self, selectedSubModeID, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "arena_components.battle_royale_component.IBattleRoyaleController"
}

### arena_components.battle_royale_component.IBattleRoyaleController.setCurrentSubModeID

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "arena_components.battle_royale_component.IBattleRoyaleController"
}

### arena_components.battle_royale_component.IBattleRoyaleController.setDefaultHangarEntryPoint

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "arena_components.battle_royale_component.IBattleRoyaleController"
}

### arena_components.battle_royale_component.IBattleRoyaleController.showIntroVideo

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "arena_components.battle_royale_component.IBattleRoyaleController"
}

### arena_components.battle_royale_component.IBattleRoyaleController.showIntroWindow

- Kind: method
- Signature: (ctx=, parent=, guiLoader=)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "arena_components.battle_royale_component.IBattleRoyaleController"
}

### arena_components.battle_royale_component.IBattleSessionProvider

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

### arena_components.battle_royale_component.IBattleSessionProvider.addArenaCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "arena_components.battle_royale_component.IBattleSessionProvider"
}

### arena_components.battle_royale_component.IBattleSessionProvider.addHitDirection

- Kind: method
- Signature: (self, hitDirYaw, attackerID, damage, isBlocked, critFlags, isHighExplosive, damagedID, attackReasonID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "arena_components.battle_royale_component.IBattleSessionProvider"
}

### arena_components.battle_royale_component.IBattleSessionProvider.addViewComponent

- Kind: method
- Signature: (self, componentID, component, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "arena_components.battle_royale_component.IBattleSessionProvider"
}

### arena_components.battle_royale_component.IBattleSessionProvider.arenaVisitor

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "arena_components.battle_royale_component.IBattleSessionProvider"
}

### arena_components.battle_royale_component.IBattleSessionProvider.battleCache

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "arena_components.battle_royale_component.IBattleSessionProvider"
}

### arena_components.battle_royale_component.IBattleSessionProvider.dynamic

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "arena_components.battle_royale_component.IBattleSessionProvider"
}

### arena_components.battle_royale_component.IBattleSessionProvider.exit

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "arena_components.battle_royale_component.IBattleSessionProvider"
}

### arena_components.battle_royale_component.IBattleSessionProvider.getArenaDP

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "arena_components.battle_royale_component.IBattleSessionProvider"
}

### arena_components.battle_royale_component.IBattleSessionProvider.getCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "arena_components.battle_royale_component.IBattleSessionProvider"
}

### arena_components.battle_royale_component.IBattleSessionProvider.getExitResult

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "arena_components.battle_royale_component.IBattleSessionProvider"
}

### arena_components.battle_royale_component.IBattleSessionProvider.handleContexChatCommand

- Kind: method
- Signature: (self, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "arena_components.battle_royale_component.IBattleSessionProvider"
}

### arena_components.battle_royale_component.IBattleSessionProvider.handleShortcutChatCommand

- Kind: method
- Signature: (self, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "arena_components.battle_royale_component.IBattleSessionProvider"
}

### arena_components.battle_royale_component.IBattleSessionProvider.invalidateVehicleState

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "arena_components.battle_royale_component.IBattleSessionProvider"
}

### arena_components.battle_royale_component.IBattleSessionProvider.invitations

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "arena_components.battle_royale_component.IBattleSessionProvider"
}

### arena_components.battle_royale_component.IBattleSessionProvider.isReplayPlaying

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "arena_components.battle_royale_component.IBattleSessionProvider"
}

### arena_components.battle_royale_component.IBattleSessionProvider.movingToRespawnBase

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "arena_components.battle_royale_component.IBattleSessionProvider"
}

### arena_components.battle_royale_component.IBattleSessionProvider.registerViewComponents

- Kind: method
- Signature: (self, *data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "arena_components.battle_royale_component.IBattleSessionProvider"
}

### arena_components.battle_royale_component.IBattleSessionProvider.registerViewComponentsCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "arena_components.battle_royale_component.IBattleSessionProvider"
}

### arena_components.battle_royale_component.IBattleSessionProvider.removeArenaCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "arena_components.battle_royale_component.IBattleSessionProvider"
}

### arena_components.battle_royale_component.IBattleSessionProvider.removeViewComponent

- Kind: method
- Signature: (self, componentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "arena_components.battle_royale_component.IBattleSessionProvider"
}

### arena_components.battle_royale_component.IBattleSessionProvider.repairPointAction

- Kind: method
- Signature: (self, repairPointIndex, action, nextActionTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "arena_components.battle_royale_component.IBattleSessionProvider"
}

### arena_components.battle_royale_component.IBattleSessionProvider.sendRequest

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "arena_components.battle_royale_component.IBattleSessionProvider"
}

### arena_components.battle_royale_component.IBattleSessionProvider.setPlayerVehicle

- Kind: method
- Signature: (self, vID, vDesc)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "arena_components.battle_royale_component.IBattleSessionProvider"
}

### arena_components.battle_royale_component.IBattleSessionProvider.setVehicleHealth

- Kind: method
- Signature: (self, isPlayerVehicle, vehicleID, newHealth, attackerID, attackReasonID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "arena_components.battle_royale_component.IBattleSessionProvider"
}

### arena_components.battle_royale_component.IBattleSessionProvider.shared

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "arena_components.battle_royale_component.IBattleSessionProvider"
}

### arena_components.battle_royale_component.IBattleSessionProvider.start

- Kind: method
- Signature: (self, setup)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "arena_components.battle_royale_component.IBattleSessionProvider"
}

### arena_components.battle_royale_component.IBattleSessionProvider.startVehicleVisual

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "arena_components.battle_royale_component.IBattleSessionProvider"
}

### arena_components.battle_royale_component.IBattleSessionProvider.stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "arena_components.battle_royale_component.IBattleSessionProvider"
}

### arena_components.battle_royale_component.IBattleSessionProvider.stopVehicleVisual

- Kind: method
- Signature: (self, vehicleID, isPlayerVehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "arena_components.battle_royale_component.IBattleSessionProvider"
}

### arena_components.battle_royale_component.IBattleSessionProvider.switchToPostmortem

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "arena_components.battle_royale_component.IBattleSessionProvider"
}

### arena_components.battle_royale_component.IBattleSessionProvider.switchVehicle

- Kind: method
- Signature: (self, vehicleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "arena_components.battle_royale_component.IBattleSessionProvider"
}

### arena_components.battle_royale_component.IBattleSessionProvider.updateAvatarPrivateStats

- Kind: method
- Signature: (self, stats)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "arena_components.battle_royale_component.IBattleSessionProvider"
}

### arena_components.battle_royale_component.IBattleSessionProvider.updateObservedVehicleData

- Kind: method
- Signature: (self, vID, extraData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "arena_components.battle_royale_component.IBattleSessionProvider"
}

### arena_components.battle_royale_component.IBattleSessionProvider.updateVehicleEffects

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "arena_components.battle_royale_component.IBattleSessionProvider"
}

### arena_components.battle_royale_component.IBattleSessionProvider.updateVehicleQuickShellChanger

- Kind: method
- Signature: (self, isActive)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "arena_components.battle_royale_component.IBattleSessionProvider"
}

### arena_components.battle_royale_component.LOG_DEBUG_DEV

- Kind: function
- Signature: (*args, **kwargs)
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

- arena_components.battle_royale_component.BattleRoyaleComponent — DECLARES_METHOD → arena_components.battle_royale_component.BattleRoyaleComponent.setBattleRoyalePlace (Runtime class dictionary)
- arena_components.battle_royale_component.BattleRoyaleComponent — DECLARES_METHOD → arena_components.battle_royale_component.BattleRoyaleComponent.setDefeatedTeams (Runtime class dictionary)
- arena_components.battle_royale_component.BattleRoyaleComponent — DECLARES_PROPERTY → arena_components.battle_royale_component.BattleRoyaleComponent.dailyBonusFactor (Runtime property descriptor)
- arena_components.battle_royale_component.BattleRoyaleComponent — DECLARES_PROPERTY → arena_components.battle_royale_component.BattleRoyaleComponent.defeatedTeams (Runtime property descriptor)
- arena_components.battle_royale_component.BattleRoyaleComponent — DECLARES_PROPERTY → arena_components.battle_royale_component.BattleRoyaleComponent.place (Runtime property descriptor)
- arena_components.battle_royale_component.BattleRoyaleComponent — INHERITS → arena_component_system.client_arena_component_system.ClientArenaComponent (Runtime class __bases__)
- arena_components.battle_royale_component.ClientArenaComponent — DECLARES_METHOD → arena_components.battle_royale_component.ClientArenaComponent.addSyncDataCallback (Runtime class dictionary)
- arena_components.battle_royale_component.ClientArenaComponent — DECLARES_METHOD → arena_components.battle_royale_component.ClientArenaComponent.destroy (Runtime class dictionary)
- arena_components.battle_royale_component.ClientArenaComponent — DECLARES_METHOD → arena_components.battle_royale_component.ClientArenaComponent.getSyncDataObjectData (Runtime class dictionary)
- arena_components.battle_royale_component.ClientArenaComponent — DECLARES_METHOD → arena_components.battle_royale_component.ClientArenaComponent.removeSyncDataCallback (Runtime class dictionary)
- arena_components.battle_royale_component.ClientArenaComponent — DECLARES_METHOD → arena_components.battle_royale_component.ClientArenaComponent.update (Runtime class dictionary)
- arena_components.battle_royale_component.ClientArenaComponent — INHERITS → components_base.component.Component (Runtime class __bases__)
- arena_components.battle_royale_component.IBattleRoyaleController — DECLARES_METHOD → arena_components.battle_royale_component.IBattleRoyaleController.fightClick (Runtime class dictionary)
- arena_components.battle_royale_component.IBattleRoyaleController — DECLARES_METHOD → arena_components.battle_royale_component.IBattleRoyaleController.getBRCoinBalance (Runtime class dictionary)
- arena_components.battle_royale_component.IBattleRoyaleController — DECLARES_METHOD → arena_components.battle_royale_component.IBattleRoyaleController.getBrCommanderSkills (Runtime class dictionary)
- arena_components.battle_royale_component.IBattleRoyaleController — DECLARES_METHOD → arena_components.battle_royale_component.IBattleRoyaleController.getCurrentSubModeID (Runtime class dictionary)
- arena_components.battle_royale_component.IBattleRoyaleController — DECLARES_METHOD → arena_components.battle_royale_component.IBattleRoyaleController.getEndTime (Runtime class dictionary)
- arena_components.battle_royale_component.IBattleRoyaleController — DECLARES_METHOD → arena_components.battle_royale_component.IBattleRoyaleController.getModeState (Runtime class dictionary)
- arena_components.battle_royale_component.IBattleRoyaleController — DECLARES_METHOD → arena_components.battle_royale_component.IBattleRoyaleController.getPerformanceGroup (Runtime class dictionary)
- arena_components.battle_royale_component.IBattleRoyaleController — DECLARES_METHOD → arena_components.battle_royale_component.IBattleRoyaleController.getProgressionPointsTableData (Runtime class dictionary)
- arena_components.battle_royale_component.IBattleRoyaleController — DECLARES_METHOD → arena_components.battle_royale_component.IBattleRoyaleController.getQuests (Runtime class dictionary)
- arena_components.battle_royale_component.IBattleRoyaleController — DECLARES_METHOD → arena_components.battle_royale_component.IBattleRoyaleController.getSTPCoinBalance (Runtime class dictionary)
- arena_components.battle_royale_component.IBattleRoyaleController — DECLARES_METHOD → arena_components.battle_royale_component.IBattleRoyaleController.getStartTime (Runtime class dictionary)
- arena_components.battle_royale_component.IBattleRoyaleController — DECLARES_METHOD → arena_components.battle_royale_component.IBattleRoyaleController.getStats (Runtime class dictionary)
- arena_components.battle_royale_component.IBattleRoyaleController — DECLARES_METHOD → arena_components.battle_royale_component.IBattleRoyaleController.getStpCoinsPerPlace (Runtime class dictionary)
- arena_components.battle_royale_component.IBattleRoyaleController — DECLARES_METHOD → arena_components.battle_royale_component.IBattleRoyaleController.getTimeLeftTillCycleEnd (Runtime class dictionary)
- arena_components.battle_royale_component.IBattleRoyaleController — DECLARES_METHOD → arena_components.battle_royale_component.IBattleRoyaleController.getTournamentBannerData (Runtime class dictionary)
- arena_components.battle_royale_component.IBattleRoyaleController — DECLARES_METHOD → arena_components.battle_royale_component.IBattleRoyaleController.getVehicleEquipment (Runtime class dictionary)
- arena_components.battle_royale_component.IBattleRoyaleController — DECLARES_METHOD → arena_components.battle_royale_component.IBattleRoyaleController.getVehicleShells (Runtime class dictionary)
- arena_components.battle_royale_component.IBattleRoyaleController — DECLARES_METHOD → arena_components.battle_royale_component.IBattleRoyaleController.hasDailyBonus (Runtime class dictionary)
- arena_components.battle_royale_component.IBattleRoyaleController — DECLARES_METHOD → arena_components.battle_royale_component.IBattleRoyaleController.isActive (Runtime class dictionary)
- arena_components.battle_royale_component.IBattleRoyaleController — DECLARES_METHOD → arena_components.battle_royale_component.IBattleRoyaleController.isBattlePassAvailable (Runtime class dictionary)
- arena_components.battle_royale_component.IBattleRoyaleController — DECLARES_METHOD → arena_components.battle_royale_component.IBattleRoyaleController.isBattleRoyaleMode (Runtime class dictionary)
- arena_components.battle_royale_component.IBattleRoyaleController — DECLARES_METHOD → arena_components.battle_royale_component.IBattleRoyaleController.isDailyQuestsRefreshAvailable (Runtime class dictionary)
- arena_components.battle_royale_component.IBattleRoyaleController — DECLARES_METHOD → arena_components.battle_royale_component.IBattleRoyaleController.isEnabled (Runtime class dictionary)
- arena_components.battle_royale_component.IBattleRoyaleController — DECLARES_METHOD → arena_components.battle_royale_component.IBattleRoyaleController.isGeneralHangarEntryPoint (Runtime class dictionary)
- arena_components.battle_royale_component.IBattleRoyaleController — DECLARES_METHOD → arena_components.battle_royale_component.IBattleRoyaleController.isInBattleRoyaleSquad (Runtime class dictionary)
- arena_components.battle_royale_component.IBattleRoyaleController — DECLARES_METHOD → arena_components.battle_royale_component.IBattleRoyaleController.isInRandomSquadSubMode (Runtime class dictionary)
- arena_components.battle_royale_component.IBattleRoyaleController — DECLARES_METHOD → arena_components.battle_royale_component.IBattleRoyaleController.isStPatrick (Runtime class dictionary)
- arena_components.battle_royale_component.IBattleRoyaleController — DECLARES_METHOD → arena_components.battle_royale_component.IBattleRoyaleController.openInfoPageWindow (Runtime class dictionary)
- arena_components.battle_royale_component.IBattleRoyaleController — DECLARES_METHOD → arena_components.battle_royale_component.IBattleRoyaleController.selectRandomBattle (Runtime class dictionary)
- arena_components.battle_royale_component.IBattleRoyaleController — DECLARES_METHOD → arena_components.battle_royale_component.IBattleRoyaleController.selectRoyaleBattle (Runtime class dictionary)
- arena_components.battle_royale_component.IBattleRoyaleController — DECLARES_METHOD → arena_components.battle_royale_component.IBattleRoyaleController.selectSubModeBattle (Runtime class dictionary)
- arena_components.battle_royale_component.IBattleRoyaleController — DECLARES_METHOD → arena_components.battle_royale_component.IBattleRoyaleController.setCurrentSubModeID (Runtime class dictionary)
- arena_components.battle_royale_component.IBattleRoyaleController — DECLARES_METHOD → arena_components.battle_royale_component.IBattleRoyaleController.setDefaultHangarEntryPoint (Runtime class dictionary)
- arena_components.battle_royale_component.IBattleRoyaleController — DECLARES_METHOD → arena_components.battle_royale_component.IBattleRoyaleController.showIntroVideo (Runtime class dictionary)
- arena_components.battle_royale_component.IBattleRoyaleController — DECLARES_METHOD → arena_components.battle_royale_component.IBattleRoyaleController.showIntroWindow (Runtime class dictionary)
- arena_components.battle_royale_component.IBattleRoyaleController — DECLARES_PROPERTY → arena_components.battle_royale_component.IBattleRoyaleController.isTournamentBannerEnabled (Runtime property descriptor)
- arena_components.battle_royale_component.IBattleRoyaleController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- arena_components.battle_royale_component.IBattleRoyaleController — INHERITS → skeletons.gui.game_control.ISeasonProvider (Runtime class __bases__)
- arena_components.battle_royale_component.IBattleSessionProvider — DECLARES_METHOD → arena_components.battle_royale_component.IBattleSessionProvider.addArenaCtrl (Runtime class dictionary)
- arena_components.battle_royale_component.IBattleSessionProvider — DECLARES_METHOD → arena_components.battle_royale_component.IBattleSessionProvider.addHitDirection (Runtime class dictionary)
- arena_components.battle_royale_component.IBattleSessionProvider — DECLARES_METHOD → arena_components.battle_royale_component.IBattleSessionProvider.addViewComponent (Runtime class dictionary)
- arena_components.battle_royale_component.IBattleSessionProvider — DECLARES_METHOD → arena_components.battle_royale_component.IBattleSessionProvider.exit (Runtime class dictionary)
- arena_components.battle_royale_component.IBattleSessionProvider — DECLARES_METHOD → arena_components.battle_royale_component.IBattleSessionProvider.getArenaDP (Runtime class dictionary)
- arena_components.battle_royale_component.IBattleSessionProvider — DECLARES_METHOD → arena_components.battle_royale_component.IBattleSessionProvider.getCtx (Runtime class dictionary)
- arena_components.battle_royale_component.IBattleSessionProvider — DECLARES_METHOD → arena_components.battle_royale_component.IBattleSessionProvider.getExitResult (Runtime class dictionary)
- arena_components.battle_royale_component.IBattleSessionProvider — DECLARES_METHOD → arena_components.battle_royale_component.IBattleSessionProvider.handleContexChatCommand (Runtime class dictionary)
- arena_components.battle_royale_component.IBattleSessionProvider — DECLARES_METHOD → arena_components.battle_royale_component.IBattleSessionProvider.handleShortcutChatCommand (Runtime class dictionary)
- arena_components.battle_royale_component.IBattleSessionProvider — DECLARES_METHOD → arena_components.battle_royale_component.IBattleSessionProvider.invalidateVehicleState (Runtime class dictionary)
- arena_components.battle_royale_component.IBattleSessionProvider — DECLARES_METHOD → arena_components.battle_royale_component.IBattleSessionProvider.movingToRespawnBase (Runtime class dictionary)
- arena_components.battle_royale_component.IBattleSessionProvider — DECLARES_METHOD → arena_components.battle_royale_component.IBattleSessionProvider.registerViewComponents (Runtime class dictionary)
- arena_components.battle_royale_component.IBattleSessionProvider — DECLARES_METHOD → arena_components.battle_royale_component.IBattleSessionProvider.registerViewComponentsCtrl (Runtime class dictionary)
- arena_components.battle_royale_component.IBattleSessionProvider — DECLARES_METHOD → arena_components.battle_royale_component.IBattleSessionProvider.removeArenaCtrl (Runtime class dictionary)
- arena_components.battle_royale_component.IBattleSessionProvider — DECLARES_METHOD → arena_components.battle_royale_component.IBattleSessionProvider.removeViewComponent (Runtime class dictionary)
- arena_components.battle_royale_component.IBattleSessionProvider — DECLARES_METHOD → arena_components.battle_royale_component.IBattleSessionProvider.repairPointAction (Runtime class dictionary)
- arena_components.battle_royale_component.IBattleSessionProvider — DECLARES_METHOD → arena_components.battle_royale_component.IBattleSessionProvider.sendRequest (Runtime class dictionary)
- arena_components.battle_royale_component.IBattleSessionProvider — DECLARES_METHOD → arena_components.battle_royale_component.IBattleSessionProvider.setPlayerVehicle (Runtime class dictionary)
- arena_components.battle_royale_component.IBattleSessionProvider — DECLARES_METHOD → arena_components.battle_royale_component.IBattleSessionProvider.setVehicleHealth (Runtime class dictionary)
- arena_components.battle_royale_component.IBattleSessionProvider — DECLARES_METHOD → arena_components.battle_royale_component.IBattleSessionProvider.start (Runtime class dictionary)
- arena_components.battle_royale_component.IBattleSessionProvider — DECLARES_METHOD → arena_components.battle_royale_component.IBattleSessionProvider.startVehicleVisual (Runtime class dictionary)
- arena_components.battle_royale_component.IBattleSessionProvider — DECLARES_METHOD → arena_components.battle_royale_component.IBattleSessionProvider.stop (Runtime class dictionary)
- arena_components.battle_royale_component.IBattleSessionProvider — DECLARES_METHOD → arena_components.battle_royale_component.IBattleSessionProvider.stopVehicleVisual (Runtime class dictionary)
- arena_components.battle_royale_component.IBattleSessionProvider — DECLARES_METHOD → arena_components.battle_royale_component.IBattleSessionProvider.switchToPostmortem (Runtime class dictionary)
- arena_components.battle_royale_component.IBattleSessionProvider — DECLARES_METHOD → arena_components.battle_royale_component.IBattleSessionProvider.switchVehicle (Runtime class dictionary)
- arena_components.battle_royale_component.IBattleSessionProvider — DECLARES_METHOD → arena_components.battle_royale_component.IBattleSessionProvider.updateAvatarPrivateStats (Runtime class dictionary)
- arena_components.battle_royale_component.IBattleSessionProvider — DECLARES_METHOD → arena_components.battle_royale_component.IBattleSessionProvider.updateObservedVehicleData (Runtime class dictionary)
- arena_components.battle_royale_component.IBattleSessionProvider — DECLARES_METHOD → arena_components.battle_royale_component.IBattleSessionProvider.updateVehicleEffects (Runtime class dictionary)
- arena_components.battle_royale_component.IBattleSessionProvider — DECLARES_METHOD → arena_components.battle_royale_component.IBattleSessionProvider.updateVehicleQuickShellChanger (Runtime class dictionary)
- arena_components.battle_royale_component.IBattleSessionProvider — DECLARES_PROPERTY → arena_components.battle_royale_component.IBattleSessionProvider.arenaVisitor (Runtime property descriptor)
- arena_components.battle_royale_component.IBattleSessionProvider — DECLARES_PROPERTY → arena_components.battle_royale_component.IBattleSessionProvider.battleCache (Runtime property descriptor)
- arena_components.battle_royale_component.IBattleSessionProvider — DECLARES_PROPERTY → arena_components.battle_royale_component.IBattleSessionProvider.dynamic (Runtime property descriptor)
- arena_components.battle_royale_component.IBattleSessionProvider — DECLARES_PROPERTY → arena_components.battle_royale_component.IBattleSessionProvider.invitations (Runtime property descriptor)
- arena_components.battle_royale_component.IBattleSessionProvider — DECLARES_PROPERTY → arena_components.battle_royale_component.IBattleSessionProvider.isReplayPlaying (Runtime property descriptor)
- arena_components.battle_royale_component.IBattleSessionProvider — DECLARES_PROPERTY → arena_components.battle_royale_component.IBattleSessionProvider.shared (Runtime property descriptor)
- arena_components.battle_royale_component.IBattleSessionProvider — INHERITS → __builtin__.object (Runtime class __bases__)
- arena_components.battle_royale_component — IMPORTS → BigWorld (Runtime module namespace reference)
- arena_components.battle_royale_component — IMPORTS → Event (Runtime module namespace reference)
- arena_components.battle_royale_component — IMPORTS → helpers.dependency (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-12T22:37:29Z | runtime_introspection | Read-only REPL inventory: 88 symbols and 89 relationships.
