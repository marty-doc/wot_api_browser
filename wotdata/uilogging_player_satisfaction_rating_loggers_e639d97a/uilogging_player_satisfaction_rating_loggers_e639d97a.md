# uilogging.player_satisfaction_rating.loggers runtime API

- Module: uilogging.player_satisfaction_rating.loggers
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:37:13Z
- Symbols: 78
- Resources: 0

## Runtime symbols

### uilogging.player_satisfaction_rating.loggers

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 38, 
  "attribute_names": [
    "ARENA_PERIOD_TO_KEY", 
    "BattleResponseLogger", 
    "BattleTeamStatsViewLogger", 
    "BigWorld", 
    "Enum", 
    "FEATURE", 
    "IBattleSessionProvider", 
    "InBattleContextMenuLogger", 
    "InviteToPlatoonLogger", 
    "KeyboardShortcutLogger", 
    "MIN_VIEW_TIME", 
    "MetricsLogger", 
    "NO_MIN_VIEW_TIME", 
    "POST_BATTLE_CM_ACTION_TO_PLAYER_SATISFACTION_CM_ACTION", 
    "PlayerSatisfactionRatingCMActions", 
    "PlayerSatisfactionRatingInfoKeys", 
    "PlayerSatisfactionRatingKeys", 
    "PlayerSatisfactionRatingLogActions", 
    "PlayerSatisfactionRatingRadialMenuActions", 
    "PlayerSatisfactionRatingViewLogger", 
    "PlayerSatisfationRatingInviteSource", 
    "PostBattleContextMenuLogger", 
    "RADIAL_MENU_ACTIONS_TO_LOGGING_ACTIONS", 
    "RadialMenuLogger", 
    "TYPE_CHECKING", 
    "_logger", 
    "_serializeAdditionalInfo", 
    "absolute_import", 
    "dependency", 
    "json", 
    "logging", 
    "noexcept"
  ]
}

### uilogging.player_satisfaction_rating.loggers.BattleResponseLogger

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "_response", 
    "_sessionProvider", 
    "onViewFinalize", 
    "setResponse"
  ], 
  "bases": [
    "uilogging.player_satisfaction_rating.loggers.PlayerSatisfactionRatingViewLogger"
  ]
}

### uilogging.player_satisfaction_rating.loggers.BattleResponseLogger.onViewFinalize

- Kind: method
- Signature: (self, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "uilogging.player_satisfaction_rating.loggers.BattleResponseLogger"
}

### uilogging.player_satisfaction_rating.loggers.BattleResponseLogger.setResponse

- Kind: method
- Signature: (self, action)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "uilogging.player_satisfaction_rating.loggers.BattleResponseLogger"
}

### uilogging.player_satisfaction_rating.loggers.BattleTeamStatsViewLogger

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_sessionProvider", 
    "onViewFinalize"
  ], 
  "bases": [
    "uilogging.player_satisfaction_rating.loggers.PlayerSatisfactionRatingViewLogger"
  ]
}

### uilogging.player_satisfaction_rating.loggers.BattleTeamStatsViewLogger.onViewFinalize

- Kind: method
- Signature: (*args, **kwArgs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "uilogging.player_satisfaction_rating.loggers.BattleTeamStatsViewLogger"
}

### uilogging.player_satisfaction_rating.loggers.Enum

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Generic enumeration.

    Derive from this class to define new enumerations.



Attributes JSON:
{
  "attribute_count": 23, 
  "attribute_names": [
    "_convert", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_", 
    "name", 
    "value"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### uilogging.player_satisfaction_rating.loggers.Enum._convert

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "uilogging.player_satisfaction_rating.loggers.Enum"
}

### uilogging.player_satisfaction_rating.loggers.FEATURE

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### uilogging.player_satisfaction_rating.loggers.IBattleSessionProvider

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

### uilogging.player_satisfaction_rating.loggers.IBattleSessionProvider.addArenaCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "uilogging.player_satisfaction_rating.loggers.IBattleSessionProvider"
}

### uilogging.player_satisfaction_rating.loggers.IBattleSessionProvider.addHitDirection

- Kind: method
- Signature: (self, hitDirYaw, attackerID, damage, isBlocked, critFlags, isHighExplosive, damagedID, attackReasonID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "uilogging.player_satisfaction_rating.loggers.IBattleSessionProvider"
}

### uilogging.player_satisfaction_rating.loggers.IBattleSessionProvider.addViewComponent

- Kind: method
- Signature: (self, componentID, component, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "uilogging.player_satisfaction_rating.loggers.IBattleSessionProvider"
}

### uilogging.player_satisfaction_rating.loggers.IBattleSessionProvider.arenaVisitor

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "uilogging.player_satisfaction_rating.loggers.IBattleSessionProvider"
}

### uilogging.player_satisfaction_rating.loggers.IBattleSessionProvider.battleCache

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "uilogging.player_satisfaction_rating.loggers.IBattleSessionProvider"
}

### uilogging.player_satisfaction_rating.loggers.IBattleSessionProvider.dynamic

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "uilogging.player_satisfaction_rating.loggers.IBattleSessionProvider"
}

### uilogging.player_satisfaction_rating.loggers.IBattleSessionProvider.exit

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "uilogging.player_satisfaction_rating.loggers.IBattleSessionProvider"
}

### uilogging.player_satisfaction_rating.loggers.IBattleSessionProvider.getArenaDP

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "uilogging.player_satisfaction_rating.loggers.IBattleSessionProvider"
}

### uilogging.player_satisfaction_rating.loggers.IBattleSessionProvider.getCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "uilogging.player_satisfaction_rating.loggers.IBattleSessionProvider"
}

### uilogging.player_satisfaction_rating.loggers.IBattleSessionProvider.getExitResult

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "uilogging.player_satisfaction_rating.loggers.IBattleSessionProvider"
}

### uilogging.player_satisfaction_rating.loggers.IBattleSessionProvider.handleContexChatCommand

- Kind: method
- Signature: (self, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "uilogging.player_satisfaction_rating.loggers.IBattleSessionProvider"
}

### uilogging.player_satisfaction_rating.loggers.IBattleSessionProvider.handleShortcutChatCommand

- Kind: method
- Signature: (self, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "uilogging.player_satisfaction_rating.loggers.IBattleSessionProvider"
}

### uilogging.player_satisfaction_rating.loggers.IBattleSessionProvider.invalidateVehicleState

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "uilogging.player_satisfaction_rating.loggers.IBattleSessionProvider"
}

### uilogging.player_satisfaction_rating.loggers.IBattleSessionProvider.invitations

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "uilogging.player_satisfaction_rating.loggers.IBattleSessionProvider"
}

### uilogging.player_satisfaction_rating.loggers.IBattleSessionProvider.isReplayPlaying

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "uilogging.player_satisfaction_rating.loggers.IBattleSessionProvider"
}

### uilogging.player_satisfaction_rating.loggers.IBattleSessionProvider.movingToRespawnBase

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "uilogging.player_satisfaction_rating.loggers.IBattleSessionProvider"
}

### uilogging.player_satisfaction_rating.loggers.IBattleSessionProvider.registerViewComponents

- Kind: method
- Signature: (self, *data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "uilogging.player_satisfaction_rating.loggers.IBattleSessionProvider"
}

### uilogging.player_satisfaction_rating.loggers.IBattleSessionProvider.registerViewComponentsCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "uilogging.player_satisfaction_rating.loggers.IBattleSessionProvider"
}

### uilogging.player_satisfaction_rating.loggers.IBattleSessionProvider.removeArenaCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "uilogging.player_satisfaction_rating.loggers.IBattleSessionProvider"
}

### uilogging.player_satisfaction_rating.loggers.IBattleSessionProvider.removeViewComponent

- Kind: method
- Signature: (self, componentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "uilogging.player_satisfaction_rating.loggers.IBattleSessionProvider"
}

### uilogging.player_satisfaction_rating.loggers.IBattleSessionProvider.repairPointAction

- Kind: method
- Signature: (self, repairPointIndex, action, nextActionTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "uilogging.player_satisfaction_rating.loggers.IBattleSessionProvider"
}

### uilogging.player_satisfaction_rating.loggers.IBattleSessionProvider.sendRequest

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "uilogging.player_satisfaction_rating.loggers.IBattleSessionProvider"
}

### uilogging.player_satisfaction_rating.loggers.IBattleSessionProvider.setPlayerVehicle

- Kind: method
- Signature: (self, vID, vDesc)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "uilogging.player_satisfaction_rating.loggers.IBattleSessionProvider"
}

### uilogging.player_satisfaction_rating.loggers.IBattleSessionProvider.setVehicleHealth

- Kind: method
- Signature: (self, isPlayerVehicle, vehicleID, newHealth, attackerID, attackReasonID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "uilogging.player_satisfaction_rating.loggers.IBattleSessionProvider"
}

### uilogging.player_satisfaction_rating.loggers.IBattleSessionProvider.shared

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "uilogging.player_satisfaction_rating.loggers.IBattleSessionProvider"
}

### uilogging.player_satisfaction_rating.loggers.IBattleSessionProvider.start

- Kind: method
- Signature: (self, setup)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "uilogging.player_satisfaction_rating.loggers.IBattleSessionProvider"
}

### uilogging.player_satisfaction_rating.loggers.IBattleSessionProvider.startVehicleVisual

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "uilogging.player_satisfaction_rating.loggers.IBattleSessionProvider"
}

### uilogging.player_satisfaction_rating.loggers.IBattleSessionProvider.stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "uilogging.player_satisfaction_rating.loggers.IBattleSessionProvider"
}

### uilogging.player_satisfaction_rating.loggers.IBattleSessionProvider.stopVehicleVisual

- Kind: method
- Signature: (self, vehicleID, isPlayerVehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "uilogging.player_satisfaction_rating.loggers.IBattleSessionProvider"
}

### uilogging.player_satisfaction_rating.loggers.IBattleSessionProvider.switchToPostmortem

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "uilogging.player_satisfaction_rating.loggers.IBattleSessionProvider"
}

### uilogging.player_satisfaction_rating.loggers.IBattleSessionProvider.switchVehicle

- Kind: method
- Signature: (self, vehicleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "uilogging.player_satisfaction_rating.loggers.IBattleSessionProvider"
}

### uilogging.player_satisfaction_rating.loggers.IBattleSessionProvider.updateAvatarPrivateStats

- Kind: method
- Signature: (self, stats)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "uilogging.player_satisfaction_rating.loggers.IBattleSessionProvider"
}

### uilogging.player_satisfaction_rating.loggers.IBattleSessionProvider.updateObservedVehicleData

- Kind: method
- Signature: (self, vID, extraData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "uilogging.player_satisfaction_rating.loggers.IBattleSessionProvider"
}

### uilogging.player_satisfaction_rating.loggers.IBattleSessionProvider.updateVehicleEffects

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "uilogging.player_satisfaction_rating.loggers.IBattleSessionProvider"
}

### uilogging.player_satisfaction_rating.loggers.IBattleSessionProvider.updateVehicleQuickShellChanger

- Kind: method
- Signature: (self, isActive)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "uilogging.player_satisfaction_rating.loggers.IBattleSessionProvider"
}

### uilogging.player_satisfaction_rating.loggers.InBattleContextMenuLogger

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "_contextMenuAction", 
    "_sessionProvider", 
    "onViewFinalize", 
    "setContextMenuAction"
  ], 
  "bases": [
    "uilogging.player_satisfaction_rating.loggers.PlayerSatisfactionRatingViewLogger"
  ]
}

### uilogging.player_satisfaction_rating.loggers.InBattleContextMenuLogger.onViewFinalize

- Kind: method
- Signature: (self, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "uilogging.player_satisfaction_rating.loggers.InBattleContextMenuLogger"
}

### uilogging.player_satisfaction_rating.loggers.InBattleContextMenuLogger.setContextMenuAction

- Kind: method
- Signature: (self, action)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "uilogging.player_satisfaction_rating.loggers.InBattleContextMenuLogger"
}

### uilogging.player_satisfaction_rating.loggers.InviteToPlatoonLogger

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "_serializeShortAdditionalInfo", 
    "_sessionProvider", 
    "logPlatoonInvite"
  ], 
  "bases": [
    "uilogging.base.logger.MetricsLogger"
  ]
}

### uilogging.player_satisfaction_rating.loggers.InviteToPlatoonLogger._serializeShortAdditionalInfo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "uilogging.player_satisfaction_rating.loggers.InviteToPlatoonLogger"
}

### uilogging.player_satisfaction_rating.loggers.InviteToPlatoonLogger.logPlatoonInvite

- Kind: method
- Signature: (*args, **kwArgs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "uilogging.player_satisfaction_rating.loggers.InviteToPlatoonLogger"
}

### uilogging.player_satisfaction_rating.loggers.KeyboardShortcutLogger

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_sessionProvider", 
    "logKeyboardShortcutAction"
  ], 
  "bases": [
    "uilogging.base.logger.MetricsLogger"
  ]
}

### uilogging.player_satisfaction_rating.loggers.KeyboardShortcutLogger.logKeyboardShortcutAction

- Kind: method
- Signature: (self, action)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "uilogging.player_satisfaction_rating.loggers.KeyboardShortcutLogger"
}

### uilogging.player_satisfaction_rating.loggers.MIN_VIEW_TIME

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.float"
}

### uilogging.player_satisfaction_rating.loggers.MetricsLogger

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "log", 
    "logOnce", 
    "stopAction"
  ], 
  "bases": [
    "uilogging.base.logger._BaseLogger"
  ]
}

### uilogging.player_satisfaction_rating.loggers.MetricsLogger.log

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "uilogging.player_satisfaction_rating.loggers.MetricsLogger"
}

### uilogging.player_satisfaction_rating.loggers.MetricsLogger.logOnce

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "uilogging.player_satisfaction_rating.loggers.MetricsLogger"
}

### uilogging.player_satisfaction_rating.loggers.MetricsLogger.stopAction

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "uilogging.player_satisfaction_rating.loggers.MetricsLogger"
}

### uilogging.player_satisfaction_rating.loggers.NO_MIN_VIEW_TIME

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.float"
}

### uilogging.player_satisfaction_rating.loggers.PlayerSatisfactionRatingCMActions

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 21, 
  "attribute_names": [
    "BLACKLIST", 
    "COMMENDATION", 
    "COMPLAIN", 
    "CREATE_PLATOON", 
    "CREATE_UNIT", 
    "FRIEND_ACTION", 
    "NO_ACTION", 
    "SEND_MESSAGE", 
    "UNTRACKED_ACTION", 
    "VOICE_MESSAGES", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### uilogging.player_satisfaction_rating.loggers.PlayerSatisfactionRatingInfoKeys

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "ARENA_ID_KEY", 
    "BATTLE_PHASE_KEY", 
    "IS_ALIVE_KEY", 
    "PHASE_TIME_KEY", 
    "PREBATTLE_ID_KEY"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### uilogging.player_satisfaction_rating.loggers.PlayerSatisfactionRatingKeys

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 19, 
  "attribute_names": [
    "BATTLE_GUI", 
    "COMMAND_WHEEL", 
    "CONTEXT_MENU", 
    "CREATE_PLATOON", 
    "HOT_KEY", 
    "RESPONSE", 
    "TEAM_SCORE_TAB", 
    "TEAM_VIEW", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### uilogging.player_satisfaction_rating.loggers.PlayerSatisfactionRatingLogActions

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "CLICK", 
    "OPENED", 
    "VIEWED", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### uilogging.player_satisfaction_rating.loggers.PlayerSatisfactionRatingRadialMenuActions

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 17, 
  "attribute_names": [
    "HELP_ASKED", 
    "HELP_PROVIDE", 
    "NO_ACTION", 
    "RETREAT", 
    "THANK_YOU", 
    "UNTRACKED_ACTION", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### uilogging.player_satisfaction_rating.loggers.PlayerSatisfactionRatingViewLogger

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "_PlayerSatisfactionRatingViewLogger__minViewTime", 
    "_item", 
    "_viewParent", 
    "onViewFinalize", 
    "onViewInitialize"
  ], 
  "bases": [
    "uilogging.base.logger.MetricsLogger"
  ]
}

### uilogging.player_satisfaction_rating.loggers.PlayerSatisfactionRatingViewLogger.onViewFinalize

- Kind: method
- Signature: (*args, **kwArgs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "uilogging.player_satisfaction_rating.loggers.PlayerSatisfactionRatingViewLogger"
}

### uilogging.player_satisfaction_rating.loggers.PlayerSatisfactionRatingViewLogger.onViewInitialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "uilogging.player_satisfaction_rating.loggers.PlayerSatisfactionRatingViewLogger"
}

### uilogging.player_satisfaction_rating.loggers.PlayerSatisfationRatingInviteSource

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "FULL_STATS_VIEW", 
    "IN_BATTLE_GUI"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### uilogging.player_satisfaction_rating.loggers.PostBattleContextMenuLogger

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_contextMenuAction", 
    "onViewFinalize", 
    "setContextMenuAction"
  ], 
  "bases": [
    "uilogging.player_satisfaction_rating.loggers.PlayerSatisfactionRatingViewLogger"
  ]
}

### uilogging.player_satisfaction_rating.loggers.PostBattleContextMenuLogger.onViewFinalize

- Kind: method
- Signature: (self, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "uilogging.player_satisfaction_rating.loggers.PostBattleContextMenuLogger"
}

### uilogging.player_satisfaction_rating.loggers.PostBattleContextMenuLogger.setContextMenuAction

- Kind: method
- Signature: (self, optionId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "uilogging.player_satisfaction_rating.loggers.PostBattleContextMenuLogger"
}

### uilogging.player_satisfaction_rating.loggers.RadialMenuLogger

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "_radialMenuAction", 
    "_sessionProvider", 
    "onViewFinalize", 
    "setRadialMenuAction"
  ], 
  "bases": [
    "uilogging.player_satisfaction_rating.loggers.PlayerSatisfactionRatingViewLogger"
  ]
}

### uilogging.player_satisfaction_rating.loggers.RadialMenuLogger.onViewFinalize

- Kind: method
- Signature: (self, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "uilogging.player_satisfaction_rating.loggers.RadialMenuLogger"
}

### uilogging.player_satisfaction_rating.loggers.RadialMenuLogger.setRadialMenuAction

- Kind: method
- Signature: (self, action)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "uilogging.player_satisfaction_rating.loggers.RadialMenuLogger"
}

### uilogging.player_satisfaction_rating.loggers.TYPE_CHECKING

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.bool"
}

### uilogging.player_satisfaction_rating.loggers._logger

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

### uilogging.player_satisfaction_rating.loggers._serializeAdditionalInfo

- Kind: function
- Signature: (sessionProvider)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### uilogging.player_satisfaction_rating.loggers.noexcept

- Kind: function
- Signature: (func)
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

- uilogging.player_satisfaction_rating.loggers.BattleResponseLogger — DECLARES_METHOD → uilogging.player_satisfaction_rating.loggers.BattleResponseLogger.onViewFinalize (Runtime class dictionary)
- uilogging.player_satisfaction_rating.loggers.BattleResponseLogger — DECLARES_METHOD → uilogging.player_satisfaction_rating.loggers.BattleResponseLogger.setResponse (Runtime class dictionary)
- uilogging.player_satisfaction_rating.loggers.BattleResponseLogger — INHERITS → uilogging.player_satisfaction_rating.loggers.PlayerSatisfactionRatingViewLogger (Runtime class __bases__)
- uilogging.player_satisfaction_rating.loggers.BattleTeamStatsViewLogger — DECLARES_METHOD → uilogging.player_satisfaction_rating.loggers.BattleTeamStatsViewLogger.onViewFinalize (Runtime class dictionary)
- uilogging.player_satisfaction_rating.loggers.BattleTeamStatsViewLogger — INHERITS → uilogging.player_satisfaction_rating.loggers.PlayerSatisfactionRatingViewLogger (Runtime class __bases__)
- uilogging.player_satisfaction_rating.loggers.Enum — DECLARES_METHOD → uilogging.player_satisfaction_rating.loggers.Enum._convert (Runtime class dictionary)
- uilogging.player_satisfaction_rating.loggers.Enum — INHERITS → __builtin__.object (Runtime class __bases__)
- uilogging.player_satisfaction_rating.loggers.IBattleSessionProvider — DECLARES_METHOD → uilogging.player_satisfaction_rating.loggers.IBattleSessionProvider.addArenaCtrl (Runtime class dictionary)
- uilogging.player_satisfaction_rating.loggers.IBattleSessionProvider — DECLARES_METHOD → uilogging.player_satisfaction_rating.loggers.IBattleSessionProvider.addHitDirection (Runtime class dictionary)
- uilogging.player_satisfaction_rating.loggers.IBattleSessionProvider — DECLARES_METHOD → uilogging.player_satisfaction_rating.loggers.IBattleSessionProvider.addViewComponent (Runtime class dictionary)
- uilogging.player_satisfaction_rating.loggers.IBattleSessionProvider — DECLARES_METHOD → uilogging.player_satisfaction_rating.loggers.IBattleSessionProvider.exit (Runtime class dictionary)
- uilogging.player_satisfaction_rating.loggers.IBattleSessionProvider — DECLARES_METHOD → uilogging.player_satisfaction_rating.loggers.IBattleSessionProvider.getArenaDP (Runtime class dictionary)
- uilogging.player_satisfaction_rating.loggers.IBattleSessionProvider — DECLARES_METHOD → uilogging.player_satisfaction_rating.loggers.IBattleSessionProvider.getCtx (Runtime class dictionary)
- uilogging.player_satisfaction_rating.loggers.IBattleSessionProvider — DECLARES_METHOD → uilogging.player_satisfaction_rating.loggers.IBattleSessionProvider.getExitResult (Runtime class dictionary)
- uilogging.player_satisfaction_rating.loggers.IBattleSessionProvider — DECLARES_METHOD → uilogging.player_satisfaction_rating.loggers.IBattleSessionProvider.handleContexChatCommand (Runtime class dictionary)
- uilogging.player_satisfaction_rating.loggers.IBattleSessionProvider — DECLARES_METHOD → uilogging.player_satisfaction_rating.loggers.IBattleSessionProvider.handleShortcutChatCommand (Runtime class dictionary)
- uilogging.player_satisfaction_rating.loggers.IBattleSessionProvider — DECLARES_METHOD → uilogging.player_satisfaction_rating.loggers.IBattleSessionProvider.invalidateVehicleState (Runtime class dictionary)
- uilogging.player_satisfaction_rating.loggers.IBattleSessionProvider — DECLARES_METHOD → uilogging.player_satisfaction_rating.loggers.IBattleSessionProvider.movingToRespawnBase (Runtime class dictionary)
- uilogging.player_satisfaction_rating.loggers.IBattleSessionProvider — DECLARES_METHOD → uilogging.player_satisfaction_rating.loggers.IBattleSessionProvider.registerViewComponents (Runtime class dictionary)
- uilogging.player_satisfaction_rating.loggers.IBattleSessionProvider — DECLARES_METHOD → uilogging.player_satisfaction_rating.loggers.IBattleSessionProvider.registerViewComponentsCtrl (Runtime class dictionary)
- uilogging.player_satisfaction_rating.loggers.IBattleSessionProvider — DECLARES_METHOD → uilogging.player_satisfaction_rating.loggers.IBattleSessionProvider.removeArenaCtrl (Runtime class dictionary)
- uilogging.player_satisfaction_rating.loggers.IBattleSessionProvider — DECLARES_METHOD → uilogging.player_satisfaction_rating.loggers.IBattleSessionProvider.removeViewComponent (Runtime class dictionary)
- uilogging.player_satisfaction_rating.loggers.IBattleSessionProvider — DECLARES_METHOD → uilogging.player_satisfaction_rating.loggers.IBattleSessionProvider.repairPointAction (Runtime class dictionary)
- uilogging.player_satisfaction_rating.loggers.IBattleSessionProvider — DECLARES_METHOD → uilogging.player_satisfaction_rating.loggers.IBattleSessionProvider.sendRequest (Runtime class dictionary)
- uilogging.player_satisfaction_rating.loggers.IBattleSessionProvider — DECLARES_METHOD → uilogging.player_satisfaction_rating.loggers.IBattleSessionProvider.setPlayerVehicle (Runtime class dictionary)
- uilogging.player_satisfaction_rating.loggers.IBattleSessionProvider — DECLARES_METHOD → uilogging.player_satisfaction_rating.loggers.IBattleSessionProvider.setVehicleHealth (Runtime class dictionary)
- uilogging.player_satisfaction_rating.loggers.IBattleSessionProvider — DECLARES_METHOD → uilogging.player_satisfaction_rating.loggers.IBattleSessionProvider.start (Runtime class dictionary)
- uilogging.player_satisfaction_rating.loggers.IBattleSessionProvider — DECLARES_METHOD → uilogging.player_satisfaction_rating.loggers.IBattleSessionProvider.startVehicleVisual (Runtime class dictionary)
- uilogging.player_satisfaction_rating.loggers.IBattleSessionProvider — DECLARES_METHOD → uilogging.player_satisfaction_rating.loggers.IBattleSessionProvider.stop (Runtime class dictionary)
- uilogging.player_satisfaction_rating.loggers.IBattleSessionProvider — DECLARES_METHOD → uilogging.player_satisfaction_rating.loggers.IBattleSessionProvider.stopVehicleVisual (Runtime class dictionary)
- uilogging.player_satisfaction_rating.loggers.IBattleSessionProvider — DECLARES_METHOD → uilogging.player_satisfaction_rating.loggers.IBattleSessionProvider.switchToPostmortem (Runtime class dictionary)
- uilogging.player_satisfaction_rating.loggers.IBattleSessionProvider — DECLARES_METHOD → uilogging.player_satisfaction_rating.loggers.IBattleSessionProvider.switchVehicle (Runtime class dictionary)
- uilogging.player_satisfaction_rating.loggers.IBattleSessionProvider — DECLARES_METHOD → uilogging.player_satisfaction_rating.loggers.IBattleSessionProvider.updateAvatarPrivateStats (Runtime class dictionary)
- uilogging.player_satisfaction_rating.loggers.IBattleSessionProvider — DECLARES_METHOD → uilogging.player_satisfaction_rating.loggers.IBattleSessionProvider.updateObservedVehicleData (Runtime class dictionary)
- uilogging.player_satisfaction_rating.loggers.IBattleSessionProvider — DECLARES_METHOD → uilogging.player_satisfaction_rating.loggers.IBattleSessionProvider.updateVehicleEffects (Runtime class dictionary)
- uilogging.player_satisfaction_rating.loggers.IBattleSessionProvider — DECLARES_METHOD → uilogging.player_satisfaction_rating.loggers.IBattleSessionProvider.updateVehicleQuickShellChanger (Runtime class dictionary)
- uilogging.player_satisfaction_rating.loggers.IBattleSessionProvider — DECLARES_PROPERTY → uilogging.player_satisfaction_rating.loggers.IBattleSessionProvider.arenaVisitor (Runtime property descriptor)
- uilogging.player_satisfaction_rating.loggers.IBattleSessionProvider — DECLARES_PROPERTY → uilogging.player_satisfaction_rating.loggers.IBattleSessionProvider.battleCache (Runtime property descriptor)
- uilogging.player_satisfaction_rating.loggers.IBattleSessionProvider — DECLARES_PROPERTY → uilogging.player_satisfaction_rating.loggers.IBattleSessionProvider.dynamic (Runtime property descriptor)
- uilogging.player_satisfaction_rating.loggers.IBattleSessionProvider — DECLARES_PROPERTY → uilogging.player_satisfaction_rating.loggers.IBattleSessionProvider.invitations (Runtime property descriptor)
- uilogging.player_satisfaction_rating.loggers.IBattleSessionProvider — DECLARES_PROPERTY → uilogging.player_satisfaction_rating.loggers.IBattleSessionProvider.isReplayPlaying (Runtime property descriptor)
- uilogging.player_satisfaction_rating.loggers.IBattleSessionProvider — DECLARES_PROPERTY → uilogging.player_satisfaction_rating.loggers.IBattleSessionProvider.shared (Runtime property descriptor)
- uilogging.player_satisfaction_rating.loggers.IBattleSessionProvider — INHERITS → __builtin__.object (Runtime class __bases__)
- uilogging.player_satisfaction_rating.loggers.InBattleContextMenuLogger — DECLARES_METHOD → uilogging.player_satisfaction_rating.loggers.InBattleContextMenuLogger.onViewFinalize (Runtime class dictionary)
- uilogging.player_satisfaction_rating.loggers.InBattleContextMenuLogger — DECLARES_METHOD → uilogging.player_satisfaction_rating.loggers.InBattleContextMenuLogger.setContextMenuAction (Runtime class dictionary)
- uilogging.player_satisfaction_rating.loggers.InBattleContextMenuLogger — INHERITS → uilogging.player_satisfaction_rating.loggers.PlayerSatisfactionRatingViewLogger (Runtime class __bases__)
- uilogging.player_satisfaction_rating.loggers.InviteToPlatoonLogger — DECLARES_METHOD → uilogging.player_satisfaction_rating.loggers.InviteToPlatoonLogger._serializeShortAdditionalInfo (Runtime class dictionary)
- uilogging.player_satisfaction_rating.loggers.InviteToPlatoonLogger — DECLARES_METHOD → uilogging.player_satisfaction_rating.loggers.InviteToPlatoonLogger.logPlatoonInvite (Runtime class dictionary)
- uilogging.player_satisfaction_rating.loggers.InviteToPlatoonLogger — INHERITS → uilogging.base.logger.MetricsLogger (Runtime class __bases__)
- uilogging.player_satisfaction_rating.loggers.KeyboardShortcutLogger — DECLARES_METHOD → uilogging.player_satisfaction_rating.loggers.KeyboardShortcutLogger.logKeyboardShortcutAction (Runtime class dictionary)
- uilogging.player_satisfaction_rating.loggers.KeyboardShortcutLogger — INHERITS → uilogging.base.logger.MetricsLogger (Runtime class __bases__)
- uilogging.player_satisfaction_rating.loggers.MetricsLogger — DECLARES_METHOD → uilogging.player_satisfaction_rating.loggers.MetricsLogger.log (Runtime class dictionary)
- uilogging.player_satisfaction_rating.loggers.MetricsLogger — DECLARES_METHOD → uilogging.player_satisfaction_rating.loggers.MetricsLogger.logOnce (Runtime class dictionary)
- uilogging.player_satisfaction_rating.loggers.MetricsLogger — DECLARES_METHOD → uilogging.player_satisfaction_rating.loggers.MetricsLogger.stopAction (Runtime class dictionary)
- uilogging.player_satisfaction_rating.loggers.MetricsLogger — INHERITS → uilogging.base.logger._BaseLogger (Runtime class __bases__)
- uilogging.player_satisfaction_rating.loggers.PlayerSatisfactionRatingCMActions — INHERITS → enum.Enum (Runtime class __bases__)
- uilogging.player_satisfaction_rating.loggers.PlayerSatisfactionRatingInfoKeys — INHERITS → __builtin__.object (Runtime class __bases__)
- uilogging.player_satisfaction_rating.loggers.PlayerSatisfactionRatingKeys — INHERITS → enum.Enum (Runtime class __bases__)
- uilogging.player_satisfaction_rating.loggers.PlayerSatisfactionRatingLogActions — INHERITS → enum.Enum (Runtime class __bases__)
- uilogging.player_satisfaction_rating.loggers.PlayerSatisfactionRatingRadialMenuActions — INHERITS → enum.Enum (Runtime class __bases__)
- uilogging.player_satisfaction_rating.loggers.PlayerSatisfactionRatingViewLogger — DECLARES_METHOD → uilogging.player_satisfaction_rating.loggers.PlayerSatisfactionRatingViewLogger.onViewFinalize (Runtime class dictionary)
- uilogging.player_satisfaction_rating.loggers.PlayerSatisfactionRatingViewLogger — DECLARES_METHOD → uilogging.player_satisfaction_rating.loggers.PlayerSatisfactionRatingViewLogger.onViewInitialize (Runtime class dictionary)
- uilogging.player_satisfaction_rating.loggers.PlayerSatisfactionRatingViewLogger — INHERITS → uilogging.base.logger.MetricsLogger (Runtime class __bases__)
- uilogging.player_satisfaction_rating.loggers.PlayerSatisfationRatingInviteSource — INHERITS → __builtin__.object (Runtime class __bases__)
- uilogging.player_satisfaction_rating.loggers.PostBattleContextMenuLogger — DECLARES_METHOD → uilogging.player_satisfaction_rating.loggers.PostBattleContextMenuLogger.onViewFinalize (Runtime class dictionary)
- uilogging.player_satisfaction_rating.loggers.PostBattleContextMenuLogger — DECLARES_METHOD → uilogging.player_satisfaction_rating.loggers.PostBattleContextMenuLogger.setContextMenuAction (Runtime class dictionary)
- uilogging.player_satisfaction_rating.loggers.PostBattleContextMenuLogger — INHERITS → uilogging.player_satisfaction_rating.loggers.PlayerSatisfactionRatingViewLogger (Runtime class __bases__)
- uilogging.player_satisfaction_rating.loggers.RadialMenuLogger — DECLARES_METHOD → uilogging.player_satisfaction_rating.loggers.RadialMenuLogger.onViewFinalize (Runtime class dictionary)
- uilogging.player_satisfaction_rating.loggers.RadialMenuLogger — DECLARES_METHOD → uilogging.player_satisfaction_rating.loggers.RadialMenuLogger.setRadialMenuAction (Runtime class dictionary)
- uilogging.player_satisfaction_rating.loggers.RadialMenuLogger — INHERITS → uilogging.player_satisfaction_rating.loggers.PlayerSatisfactionRatingViewLogger (Runtime class __bases__)
- uilogging.player_satisfaction_rating.loggers — EXPOSES_RUNTIME_INSTANCE → BWLogging.BWLogger (Instance found in module global namespace)
- uilogging.player_satisfaction_rating.loggers — IMPORTS → BigWorld (Runtime module namespace reference)
- uilogging.player_satisfaction_rating.loggers — IMPORTS → helpers.dependency (Runtime module namespace reference)
- uilogging.player_satisfaction_rating.loggers — IMPORTS → json (Runtime module namespace reference)
- uilogging.player_satisfaction_rating.loggers — IMPORTS → logging (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:37:13Z | runtime_introspection | Read-only REPL inventory: 78 symbols and 75 relationships.
