# comp7.gui.battle_results.composer runtime API

- Module: comp7.gui.battle_results.composer
- Status: runtime_inspected
- Last researched (UTC): 2026-12-12T22:38:38Z
- Symbols: 85
- Resources: 0

## Runtime symbols

### comp7.gui.battle_results.composer

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 24, 
  "attribute_names": [
    "ARENA_BONUS_TYPE", 
    "BattleResults", 
    "Comp7StatsComposer", 
    "IBattleSessionProvider", 
    "PLAYER_TEAM_RESULT", 
    "StatsComposer", 
    "TournamentComp7StatsComposer", 
    "TrainingComp7StatsComposer", 
    "WinStatus", 
    "_setBattleWinStatus", 
    "absolute_import", 
    "comp7_templates", 
    "dependency", 
    "isDeserter", 
    "pushNoBattleResultsDataMessage", 
    "showBattleResultsWindow", 
    "templates", 
    "typing"
  ]
}

### comp7.gui.battle_results.composer.ARENA_BONUS_TYPE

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

### comp7.gui.battle_results.composer.BattleResults

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

BattleResults(results, reusable)

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "results", 
    "reusable"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

### comp7.gui.battle_results.composer.BattleResults._asdict

- Kind: method
- Signature: (t)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.battle_results.composer.BattleResults"
}

### comp7.gui.battle_results.composer.BattleResults._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new BattleResults object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "comp7.gui.battle_results.composer.BattleResults"
}

### comp7.gui.battle_results.composer.BattleResults._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new BattleResults object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "comp7.gui.battle_results.composer.BattleResults"
}

### comp7.gui.battle_results.composer.BattleResults.results

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 0

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.battle_results.composer.BattleResults"
}

### comp7.gui.battle_results.composer.BattleResults.reusable

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 1

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.battle_results.composer.BattleResults"
}

### comp7.gui.battle_results.composer.Comp7StatsComposer

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "_Comp7StatsComposer__sessionProvider", 
    "_getBattlePassBlock", 
    "getResults", 
    "onResultsPosted", 
    "onShowResults", 
    "setResults"
  ], 
  "bases": [
    "gui.battle_results.composer.StatsComposer"
  ]
}

### comp7.gui.battle_results.composer.Comp7StatsComposer._getBattlePassBlock

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.battle_results.composer.Comp7StatsComposer"
}

### comp7.gui.battle_results.composer.Comp7StatsComposer.getResults

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.battle_results.composer.Comp7StatsComposer"
}

### comp7.gui.battle_results.composer.Comp7StatsComposer.onResultsPosted

- Kind: method
- Signature: (self, arenaUniqueID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.battle_results.composer.Comp7StatsComposer"
}

### comp7.gui.battle_results.composer.Comp7StatsComposer.onShowResults

- Kind: method
- Signature: (arenaUniqueID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.battle_results.composer.Comp7StatsComposer"
}

### comp7.gui.battle_results.composer.Comp7StatsComposer.setResults

- Kind: method
- Signature: (self, results, reusable)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.battle_results.composer.Comp7StatsComposer"
}

### comp7.gui.battle_results.composer.IBattleSessionProvider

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

### comp7.gui.battle_results.composer.IBattleSessionProvider.addArenaCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.battle_results.composer.IBattleSessionProvider"
}

### comp7.gui.battle_results.composer.IBattleSessionProvider.addHitDirection

- Kind: method
- Signature: (self, hitDirYaw, attackerID, damage, isBlocked, critFlags, isHighExplosive, damagedID, attackReasonID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.battle_results.composer.IBattleSessionProvider"
}

### comp7.gui.battle_results.composer.IBattleSessionProvider.addViewComponent

- Kind: method
- Signature: (self, componentID, component, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.battle_results.composer.IBattleSessionProvider"
}

### comp7.gui.battle_results.composer.IBattleSessionProvider.arenaVisitor

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.battle_results.composer.IBattleSessionProvider"
}

### comp7.gui.battle_results.composer.IBattleSessionProvider.battleCache

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.battle_results.composer.IBattleSessionProvider"
}

### comp7.gui.battle_results.composer.IBattleSessionProvider.dynamic

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.battle_results.composer.IBattleSessionProvider"
}

### comp7.gui.battle_results.composer.IBattleSessionProvider.exit

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.battle_results.composer.IBattleSessionProvider"
}

### comp7.gui.battle_results.composer.IBattleSessionProvider.getArenaDP

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.battle_results.composer.IBattleSessionProvider"
}

### comp7.gui.battle_results.composer.IBattleSessionProvider.getCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.battle_results.composer.IBattleSessionProvider"
}

### comp7.gui.battle_results.composer.IBattleSessionProvider.getExitResult

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.battle_results.composer.IBattleSessionProvider"
}

### comp7.gui.battle_results.composer.IBattleSessionProvider.handleContexChatCommand

- Kind: method
- Signature: (self, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.battle_results.composer.IBattleSessionProvider"
}

### comp7.gui.battle_results.composer.IBattleSessionProvider.handleShortcutChatCommand

- Kind: method
- Signature: (self, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.battle_results.composer.IBattleSessionProvider"
}

### comp7.gui.battle_results.composer.IBattleSessionProvider.invalidateVehicleState

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.battle_results.composer.IBattleSessionProvider"
}

### comp7.gui.battle_results.composer.IBattleSessionProvider.invitations

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.battle_results.composer.IBattleSessionProvider"
}

### comp7.gui.battle_results.composer.IBattleSessionProvider.isReplayPlaying

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.battle_results.composer.IBattleSessionProvider"
}

### comp7.gui.battle_results.composer.IBattleSessionProvider.movingToRespawnBase

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.battle_results.composer.IBattleSessionProvider"
}

### comp7.gui.battle_results.composer.IBattleSessionProvider.registerViewComponents

- Kind: method
- Signature: (self, *data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.battle_results.composer.IBattleSessionProvider"
}

### comp7.gui.battle_results.composer.IBattleSessionProvider.registerViewComponentsCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.battle_results.composer.IBattleSessionProvider"
}

### comp7.gui.battle_results.composer.IBattleSessionProvider.removeArenaCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.battle_results.composer.IBattleSessionProvider"
}

### comp7.gui.battle_results.composer.IBattleSessionProvider.removeViewComponent

- Kind: method
- Signature: (self, componentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.battle_results.composer.IBattleSessionProvider"
}

### comp7.gui.battle_results.composer.IBattleSessionProvider.repairPointAction

- Kind: method
- Signature: (self, repairPointIndex, action, nextActionTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.battle_results.composer.IBattleSessionProvider"
}

### comp7.gui.battle_results.composer.IBattleSessionProvider.sendRequest

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.battle_results.composer.IBattleSessionProvider"
}

### comp7.gui.battle_results.composer.IBattleSessionProvider.setPlayerVehicle

- Kind: method
- Signature: (self, vID, vDesc)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.battle_results.composer.IBattleSessionProvider"
}

### comp7.gui.battle_results.composer.IBattleSessionProvider.setVehicleHealth

- Kind: method
- Signature: (self, isPlayerVehicle, vehicleID, newHealth, attackerID, attackReasonID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.battle_results.composer.IBattleSessionProvider"
}

### comp7.gui.battle_results.composer.IBattleSessionProvider.shared

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.battle_results.composer.IBattleSessionProvider"
}

### comp7.gui.battle_results.composer.IBattleSessionProvider.start

- Kind: method
- Signature: (self, setup)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.battle_results.composer.IBattleSessionProvider"
}

### comp7.gui.battle_results.composer.IBattleSessionProvider.startVehicleVisual

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.battle_results.composer.IBattleSessionProvider"
}

### comp7.gui.battle_results.composer.IBattleSessionProvider.stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.battle_results.composer.IBattleSessionProvider"
}

### comp7.gui.battle_results.composer.IBattleSessionProvider.stopVehicleVisual

- Kind: method
- Signature: (self, vehicleID, isPlayerVehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.battle_results.composer.IBattleSessionProvider"
}

### comp7.gui.battle_results.composer.IBattleSessionProvider.switchToPostmortem

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.battle_results.composer.IBattleSessionProvider"
}

### comp7.gui.battle_results.composer.IBattleSessionProvider.switchVehicle

- Kind: method
- Signature: (self, vehicleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.battle_results.composer.IBattleSessionProvider"
}

### comp7.gui.battle_results.composer.IBattleSessionProvider.updateAvatarPrivateStats

- Kind: method
- Signature: (self, stats)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.battle_results.composer.IBattleSessionProvider"
}

### comp7.gui.battle_results.composer.IBattleSessionProvider.updateObservedVehicleData

- Kind: method
- Signature: (self, vID, extraData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.battle_results.composer.IBattleSessionProvider"
}

### comp7.gui.battle_results.composer.IBattleSessionProvider.updateVehicleEffects

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.battle_results.composer.IBattleSessionProvider"
}

### comp7.gui.battle_results.composer.IBattleSessionProvider.updateVehicleQuickShellChanger

- Kind: method
- Signature: (self, isActive)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.battle_results.composer.IBattleSessionProvider"
}

### comp7.gui.battle_results.composer.PLAYER_TEAM_RESULT

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "DEFEAT", 
    "DRAW", 
    "ENDED", 
    "WIN"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### comp7.gui.battle_results.composer.StatsComposer

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "_block", 
    "_getBattlePassBlock", 
    "_registerTabs", 
    "clear", 
    "getVO", 
    "onResultsPosted", 
    "onShowResults", 
    "setResults"
  ], 
  "bases": [
    "gui.battle_results.stats_ctrl.IBattleResultStatsCtrl"
  ]
}

### comp7.gui.battle_results.composer.StatsComposer._getBattlePassBlock

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.battle_results.composer.StatsComposer"
}

### comp7.gui.battle_results.composer.StatsComposer._registerTabs

- Kind: method
- Signature: (self, reusable)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.battle_results.composer.StatsComposer"
}

### comp7.gui.battle_results.composer.StatsComposer.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.battle_results.composer.StatsComposer"
}

### comp7.gui.battle_results.composer.StatsComposer.getVO

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.battle_results.composer.StatsComposer"
}

### comp7.gui.battle_results.composer.StatsComposer.onResultsPosted

- Kind: method
- Signature: (self, arenaUniqueID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.battle_results.composer.StatsComposer"
}

### comp7.gui.battle_results.composer.StatsComposer.onShowResults

- Kind: method
- Signature: (arenaUniqueID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.battle_results.composer.StatsComposer"
}

### comp7.gui.battle_results.composer.StatsComposer.setResults

- Kind: method
- Signature: (self, results, reusable)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.battle_results.composer.StatsComposer"
}

### comp7.gui.battle_results.composer.TournamentComp7StatsComposer

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "_TournamentComp7StatsComposer__sessionProvider", 
    "_getBattlePassBlock", 
    "getResults", 
    "onResultsPosted", 
    "onShowResults", 
    "representativeArenaBonusType", 
    "setResults"
  ], 
  "bases": [
    "gui.battle_results.composer.StatsComposer"
  ]
}

### comp7.gui.battle_results.composer.TournamentComp7StatsComposer._getBattlePassBlock

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.battle_results.composer.TournamentComp7StatsComposer"
}

### comp7.gui.battle_results.composer.TournamentComp7StatsComposer.getResults

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.battle_results.composer.TournamentComp7StatsComposer"
}

### comp7.gui.battle_results.composer.TournamentComp7StatsComposer.onResultsPosted

- Kind: method
- Signature: (self, arenaUniqueID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.battle_results.composer.TournamentComp7StatsComposer"
}

### comp7.gui.battle_results.composer.TournamentComp7StatsComposer.onShowResults

- Kind: method
- Signature: (arenaUniqueID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.battle_results.composer.TournamentComp7StatsComposer"
}

### comp7.gui.battle_results.composer.TournamentComp7StatsComposer.representativeArenaBonusType

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.battle_results.composer.TournamentComp7StatsComposer"
}

### comp7.gui.battle_results.composer.TournamentComp7StatsComposer.setResults

- Kind: method
- Signature: (self, results, reusable)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.battle_results.composer.TournamentComp7StatsComposer"
}

### comp7.gui.battle_results.composer.TrainingComp7StatsComposer

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "_TrainingComp7StatsComposer__sessionProvider", 
    "_getBattlePassBlock", 
    "getResults", 
    "onResultsPosted", 
    "onShowResults", 
    "representativeArenaBonusType", 
    "setResults"
  ], 
  "bases": [
    "gui.battle_results.composer.StatsComposer"
  ]
}

### comp7.gui.battle_results.composer.TrainingComp7StatsComposer._getBattlePassBlock

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.battle_results.composer.TrainingComp7StatsComposer"
}

### comp7.gui.battle_results.composer.TrainingComp7StatsComposer.getResults

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.battle_results.composer.TrainingComp7StatsComposer"
}

### comp7.gui.battle_results.composer.TrainingComp7StatsComposer.onResultsPosted

- Kind: method
- Signature: (self, arenaUniqueID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.battle_results.composer.TrainingComp7StatsComposer"
}

### comp7.gui.battle_results.composer.TrainingComp7StatsComposer.onShowResults

- Kind: method
- Signature: (arenaUniqueID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.battle_results.composer.TrainingComp7StatsComposer"
}

### comp7.gui.battle_results.composer.TrainingComp7StatsComposer.representativeArenaBonusType

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.battle_results.composer.TrainingComp7StatsComposer"
}

### comp7.gui.battle_results.composer.TrainingComp7StatsComposer.setResults

- Kind: method
- Signature: (self, results, reusable)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.battle_results.composer.TrainingComp7StatsComposer"
}

### comp7.gui.battle_results.composer.WinStatus

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 15, 
  "attribute_names": [
    "DRAW", 
    "LOSE", 
    "WIN", 
    "empty", 
    "fromWinnerTeam", 
    "getStatus", 
    "isDraw", 
    "isLose", 
    "isValid", 
    "isWin"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### comp7.gui.battle_results.composer.WinStatus.empty

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.battle_results.composer.WinStatus"
}

### comp7.gui.battle_results.composer.WinStatus.fromWinnerTeam

- Kind: method
- Signature: (cls, winnerTeam, isAlly)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.battle_results.composer.WinStatus"
}

### comp7.gui.battle_results.composer.WinStatus.getStatus

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.battle_results.composer.WinStatus"
}

### comp7.gui.battle_results.composer.WinStatus.isDraw

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.battle_results.composer.WinStatus"
}

### comp7.gui.battle_results.composer.WinStatus.isLose

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.battle_results.composer.WinStatus"
}

### comp7.gui.battle_results.composer.WinStatus.isValid

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.battle_results.composer.WinStatus"
}

### comp7.gui.battle_results.composer.WinStatus.isWin

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.battle_results.composer.WinStatus"
}

### comp7.gui.battle_results.composer._setBattleWinStatus

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### comp7.gui.battle_results.composer.isDeserter

- Kind: function
- Signature: (reusable)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### comp7.gui.battle_results.composer.pushNoBattleResultsDataMessage

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### comp7.gui.battle_results.composer.showBattleResultsWindow

- Kind: function
- Signature: (arenaUniqueID, bonusType)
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

- comp7.gui.battle_results.composer.BattleResults — DECLARES_METHOD → comp7.gui.battle_results.composer.BattleResults._asdict (Runtime class dictionary)
- comp7.gui.battle_results.composer.BattleResults — DECLARES_METHOD → comp7.gui.battle_results.composer.BattleResults._make (Runtime class dictionary)
- comp7.gui.battle_results.composer.BattleResults — DECLARES_METHOD → comp7.gui.battle_results.composer.BattleResults._replace (Runtime class dictionary)
- comp7.gui.battle_results.composer.BattleResults — DECLARES_PROPERTY → comp7.gui.battle_results.composer.BattleResults.results (Runtime property descriptor)
- comp7.gui.battle_results.composer.BattleResults — DECLARES_PROPERTY → comp7.gui.battle_results.composer.BattleResults.reusable (Runtime property descriptor)
- comp7.gui.battle_results.composer.BattleResults — INHERITS → __builtin__.tuple (Runtime class __bases__)
- comp7.gui.battle_results.composer.Comp7StatsComposer — DECLARES_METHOD → comp7.gui.battle_results.composer.Comp7StatsComposer._getBattlePassBlock (Runtime class dictionary)
- comp7.gui.battle_results.composer.Comp7StatsComposer — DECLARES_METHOD → comp7.gui.battle_results.composer.Comp7StatsComposer.getResults (Runtime class dictionary)
- comp7.gui.battle_results.composer.Comp7StatsComposer — DECLARES_METHOD → comp7.gui.battle_results.composer.Comp7StatsComposer.onResultsPosted (Runtime class dictionary)
- comp7.gui.battle_results.composer.Comp7StatsComposer — DECLARES_METHOD → comp7.gui.battle_results.composer.Comp7StatsComposer.onShowResults (Runtime class dictionary)
- comp7.gui.battle_results.composer.Comp7StatsComposer — DECLARES_METHOD → comp7.gui.battle_results.composer.Comp7StatsComposer.setResults (Runtime class dictionary)
- comp7.gui.battle_results.composer.Comp7StatsComposer — INHERITS → gui.battle_results.composer.StatsComposer (Runtime class __bases__)
- comp7.gui.battle_results.composer.IBattleSessionProvider — DECLARES_METHOD → comp7.gui.battle_results.composer.IBattleSessionProvider.addArenaCtrl (Runtime class dictionary)
- comp7.gui.battle_results.composer.IBattleSessionProvider — DECLARES_METHOD → comp7.gui.battle_results.composer.IBattleSessionProvider.addHitDirection (Runtime class dictionary)
- comp7.gui.battle_results.composer.IBattleSessionProvider — DECLARES_METHOD → comp7.gui.battle_results.composer.IBattleSessionProvider.addViewComponent (Runtime class dictionary)
- comp7.gui.battle_results.composer.IBattleSessionProvider — DECLARES_METHOD → comp7.gui.battle_results.composer.IBattleSessionProvider.exit (Runtime class dictionary)
- comp7.gui.battle_results.composer.IBattleSessionProvider — DECLARES_METHOD → comp7.gui.battle_results.composer.IBattleSessionProvider.getArenaDP (Runtime class dictionary)
- comp7.gui.battle_results.composer.IBattleSessionProvider — DECLARES_METHOD → comp7.gui.battle_results.composer.IBattleSessionProvider.getCtx (Runtime class dictionary)
- comp7.gui.battle_results.composer.IBattleSessionProvider — DECLARES_METHOD → comp7.gui.battle_results.composer.IBattleSessionProvider.getExitResult (Runtime class dictionary)
- comp7.gui.battle_results.composer.IBattleSessionProvider — DECLARES_METHOD → comp7.gui.battle_results.composer.IBattleSessionProvider.handleContexChatCommand (Runtime class dictionary)
- comp7.gui.battle_results.composer.IBattleSessionProvider — DECLARES_METHOD → comp7.gui.battle_results.composer.IBattleSessionProvider.handleShortcutChatCommand (Runtime class dictionary)
- comp7.gui.battle_results.composer.IBattleSessionProvider — DECLARES_METHOD → comp7.gui.battle_results.composer.IBattleSessionProvider.invalidateVehicleState (Runtime class dictionary)
- comp7.gui.battle_results.composer.IBattleSessionProvider — DECLARES_METHOD → comp7.gui.battle_results.composer.IBattleSessionProvider.movingToRespawnBase (Runtime class dictionary)
- comp7.gui.battle_results.composer.IBattleSessionProvider — DECLARES_METHOD → comp7.gui.battle_results.composer.IBattleSessionProvider.registerViewComponents (Runtime class dictionary)
- comp7.gui.battle_results.composer.IBattleSessionProvider — DECLARES_METHOD → comp7.gui.battle_results.composer.IBattleSessionProvider.registerViewComponentsCtrl (Runtime class dictionary)
- comp7.gui.battle_results.composer.IBattleSessionProvider — DECLARES_METHOD → comp7.gui.battle_results.composer.IBattleSessionProvider.removeArenaCtrl (Runtime class dictionary)
- comp7.gui.battle_results.composer.IBattleSessionProvider — DECLARES_METHOD → comp7.gui.battle_results.composer.IBattleSessionProvider.removeViewComponent (Runtime class dictionary)
- comp7.gui.battle_results.composer.IBattleSessionProvider — DECLARES_METHOD → comp7.gui.battle_results.composer.IBattleSessionProvider.repairPointAction (Runtime class dictionary)
- comp7.gui.battle_results.composer.IBattleSessionProvider — DECLARES_METHOD → comp7.gui.battle_results.composer.IBattleSessionProvider.sendRequest (Runtime class dictionary)
- comp7.gui.battle_results.composer.IBattleSessionProvider — DECLARES_METHOD → comp7.gui.battle_results.composer.IBattleSessionProvider.setPlayerVehicle (Runtime class dictionary)
- comp7.gui.battle_results.composer.IBattleSessionProvider — DECLARES_METHOD → comp7.gui.battle_results.composer.IBattleSessionProvider.setVehicleHealth (Runtime class dictionary)
- comp7.gui.battle_results.composer.IBattleSessionProvider — DECLARES_METHOD → comp7.gui.battle_results.composer.IBattleSessionProvider.start (Runtime class dictionary)
- comp7.gui.battle_results.composer.IBattleSessionProvider — DECLARES_METHOD → comp7.gui.battle_results.composer.IBattleSessionProvider.startVehicleVisual (Runtime class dictionary)
- comp7.gui.battle_results.composer.IBattleSessionProvider — DECLARES_METHOD → comp7.gui.battle_results.composer.IBattleSessionProvider.stop (Runtime class dictionary)
- comp7.gui.battle_results.composer.IBattleSessionProvider — DECLARES_METHOD → comp7.gui.battle_results.composer.IBattleSessionProvider.stopVehicleVisual (Runtime class dictionary)
- comp7.gui.battle_results.composer.IBattleSessionProvider — DECLARES_METHOD → comp7.gui.battle_results.composer.IBattleSessionProvider.switchToPostmortem (Runtime class dictionary)
- comp7.gui.battle_results.composer.IBattleSessionProvider — DECLARES_METHOD → comp7.gui.battle_results.composer.IBattleSessionProvider.switchVehicle (Runtime class dictionary)
- comp7.gui.battle_results.composer.IBattleSessionProvider — DECLARES_METHOD → comp7.gui.battle_results.composer.IBattleSessionProvider.updateAvatarPrivateStats (Runtime class dictionary)
- comp7.gui.battle_results.composer.IBattleSessionProvider — DECLARES_METHOD → comp7.gui.battle_results.composer.IBattleSessionProvider.updateObservedVehicleData (Runtime class dictionary)
- comp7.gui.battle_results.composer.IBattleSessionProvider — DECLARES_METHOD → comp7.gui.battle_results.composer.IBattleSessionProvider.updateVehicleEffects (Runtime class dictionary)
- comp7.gui.battle_results.composer.IBattleSessionProvider — DECLARES_METHOD → comp7.gui.battle_results.composer.IBattleSessionProvider.updateVehicleQuickShellChanger (Runtime class dictionary)
- comp7.gui.battle_results.composer.IBattleSessionProvider — DECLARES_PROPERTY → comp7.gui.battle_results.composer.IBattleSessionProvider.arenaVisitor (Runtime property descriptor)
- comp7.gui.battle_results.composer.IBattleSessionProvider — DECLARES_PROPERTY → comp7.gui.battle_results.composer.IBattleSessionProvider.battleCache (Runtime property descriptor)
- comp7.gui.battle_results.composer.IBattleSessionProvider — DECLARES_PROPERTY → comp7.gui.battle_results.composer.IBattleSessionProvider.dynamic (Runtime property descriptor)
- comp7.gui.battle_results.composer.IBattleSessionProvider — DECLARES_PROPERTY → comp7.gui.battle_results.composer.IBattleSessionProvider.invitations (Runtime property descriptor)
- comp7.gui.battle_results.composer.IBattleSessionProvider — DECLARES_PROPERTY → comp7.gui.battle_results.composer.IBattleSessionProvider.isReplayPlaying (Runtime property descriptor)
- comp7.gui.battle_results.composer.IBattleSessionProvider — DECLARES_PROPERTY → comp7.gui.battle_results.composer.IBattleSessionProvider.shared (Runtime property descriptor)
- comp7.gui.battle_results.composer.IBattleSessionProvider — INHERITS → __builtin__.object (Runtime class __bases__)
- comp7.gui.battle_results.composer.PLAYER_TEAM_RESULT — INHERITS → __builtin__.object (Runtime class __bases__)
- comp7.gui.battle_results.composer.StatsComposer — DECLARES_METHOD → comp7.gui.battle_results.composer.StatsComposer._getBattlePassBlock (Runtime class dictionary)
- comp7.gui.battle_results.composer.StatsComposer — DECLARES_METHOD → comp7.gui.battle_results.composer.StatsComposer._registerTabs (Runtime class dictionary)
- comp7.gui.battle_results.composer.StatsComposer — DECLARES_METHOD → comp7.gui.battle_results.composer.StatsComposer.clear (Runtime class dictionary)
- comp7.gui.battle_results.composer.StatsComposer — DECLARES_METHOD → comp7.gui.battle_results.composer.StatsComposer.getVO (Runtime class dictionary)
- comp7.gui.battle_results.composer.StatsComposer — DECLARES_METHOD → comp7.gui.battle_results.composer.StatsComposer.onResultsPosted (Runtime class dictionary)
- comp7.gui.battle_results.composer.StatsComposer — DECLARES_METHOD → comp7.gui.battle_results.composer.StatsComposer.onShowResults (Runtime class dictionary)
- comp7.gui.battle_results.composer.StatsComposer — DECLARES_METHOD → comp7.gui.battle_results.composer.StatsComposer.setResults (Runtime class dictionary)
- comp7.gui.battle_results.composer.StatsComposer — INHERITS → gui.battle_results.stats_ctrl.IBattleResultStatsCtrl (Runtime class __bases__)
- comp7.gui.battle_results.composer.TournamentComp7StatsComposer — DECLARES_METHOD → comp7.gui.battle_results.composer.TournamentComp7StatsComposer._getBattlePassBlock (Runtime class dictionary)
- comp7.gui.battle_results.composer.TournamentComp7StatsComposer — DECLARES_METHOD → comp7.gui.battle_results.composer.TournamentComp7StatsComposer.getResults (Runtime class dictionary)
- comp7.gui.battle_results.composer.TournamentComp7StatsComposer — DECLARES_METHOD → comp7.gui.battle_results.composer.TournamentComp7StatsComposer.onResultsPosted (Runtime class dictionary)
- comp7.gui.battle_results.composer.TournamentComp7StatsComposer — DECLARES_METHOD → comp7.gui.battle_results.composer.TournamentComp7StatsComposer.onShowResults (Runtime class dictionary)
- comp7.gui.battle_results.composer.TournamentComp7StatsComposer — DECLARES_METHOD → comp7.gui.battle_results.composer.TournamentComp7StatsComposer.representativeArenaBonusType (Runtime class dictionary)
- comp7.gui.battle_results.composer.TournamentComp7StatsComposer — DECLARES_METHOD → comp7.gui.battle_results.composer.TournamentComp7StatsComposer.setResults (Runtime class dictionary)
- comp7.gui.battle_results.composer.TournamentComp7StatsComposer — INHERITS → gui.battle_results.composer.StatsComposer (Runtime class __bases__)
- comp7.gui.battle_results.composer.TrainingComp7StatsComposer — DECLARES_METHOD → comp7.gui.battle_results.composer.TrainingComp7StatsComposer._getBattlePassBlock (Runtime class dictionary)
- comp7.gui.battle_results.composer.TrainingComp7StatsComposer — DECLARES_METHOD → comp7.gui.battle_results.composer.TrainingComp7StatsComposer.getResults (Runtime class dictionary)
- comp7.gui.battle_results.composer.TrainingComp7StatsComposer — DECLARES_METHOD → comp7.gui.battle_results.composer.TrainingComp7StatsComposer.onResultsPosted (Runtime class dictionary)
- comp7.gui.battle_results.composer.TrainingComp7StatsComposer — DECLARES_METHOD → comp7.gui.battle_results.composer.TrainingComp7StatsComposer.onShowResults (Runtime class dictionary)
- comp7.gui.battle_results.composer.TrainingComp7StatsComposer — DECLARES_METHOD → comp7.gui.battle_results.composer.TrainingComp7StatsComposer.representativeArenaBonusType (Runtime class dictionary)
- comp7.gui.battle_results.composer.TrainingComp7StatsComposer — DECLARES_METHOD → comp7.gui.battle_results.composer.TrainingComp7StatsComposer.setResults (Runtime class dictionary)
- comp7.gui.battle_results.composer.TrainingComp7StatsComposer — INHERITS → gui.battle_results.composer.StatsComposer (Runtime class __bases__)
- comp7.gui.battle_results.composer.WinStatus — DECLARES_METHOD → comp7.gui.battle_results.composer.WinStatus.empty (Runtime class dictionary)
- comp7.gui.battle_results.composer.WinStatus — DECLARES_METHOD → comp7.gui.battle_results.composer.WinStatus.fromWinnerTeam (Runtime class dictionary)
- comp7.gui.battle_results.composer.WinStatus — DECLARES_METHOD → comp7.gui.battle_results.composer.WinStatus.getStatus (Runtime class dictionary)
- comp7.gui.battle_results.composer.WinStatus — DECLARES_METHOD → comp7.gui.battle_results.composer.WinStatus.isDraw (Runtime class dictionary)
- comp7.gui.battle_results.composer.WinStatus — DECLARES_METHOD → comp7.gui.battle_results.composer.WinStatus.isLose (Runtime class dictionary)
- comp7.gui.battle_results.composer.WinStatus — DECLARES_METHOD → comp7.gui.battle_results.composer.WinStatus.isValid (Runtime class dictionary)
- comp7.gui.battle_results.composer.WinStatus — DECLARES_METHOD → comp7.gui.battle_results.composer.WinStatus.isWin (Runtime class dictionary)
- comp7.gui.battle_results.composer.WinStatus — INHERITS → __builtin__.object (Runtime class __bases__)
- comp7.gui.battle_results.composer — IMPORTS → comp7.gui.battle_results.templates.comp7_templates (Runtime module namespace reference)
- comp7.gui.battle_results.composer — IMPORTS → gui.battle_results.templates (Runtime module namespace reference)
- comp7.gui.battle_results.composer — IMPORTS → helpers.dependency (Runtime module namespace reference)
- comp7.gui.battle_results.composer — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-12T22:38:38Z | runtime_introspection | Read-only REPL inventory: 85 symbols and 83 relationships.
