# messenger.proto.bw_chat2.battle_chat_cmd runtime API

- Module: messenger.proto.bw_chat2.battle_chat_cmd
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:34:23Z
- Symbols: 175
- Resources: 0

## Runtime symbols

### messenger.proto.bw_chat2.battle_chat_cmd

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 74, 
  "attribute_names": [
    "AUTOCOMMIT_COMMAND_NAMES", 
    "BASE_CMD_NAMES", 
    "BATTLE_CHANNEL", 
    "BATTLE_CHAT_COMMANDS", 
    "BATTLE_CHAT_COMMANDS_BY_NAMES", 
    "BATTLE_CHAT_COMMAND_NAMES", 
    "BattleCommandFactory", 
    "CommendationsState", 
    "EPIC_GLOBAL_CMD_NAMES", 
    "IBattleCommandFactory", 
    "IBattleSessionProvider", 
    "LOCATION_CMD_NAMES", 
    "LOG_ERROR", 
    "Math", 
    "OBJECTIVE_CMD_NAMES", 
    "OutChatCommand", 
    "PROTO_TYPE", 
    "R", 
    "ReceivedBattleChatCommand", 
    "TARGETED_VEHICLE_CMD_NAMES", 
    "TARGET_CMD_NAMES", 
    "TARGET_POINT_CMD_NAMES", 
    "TYPE_CHECKING", 
    "_ACTIONS", 
    "_AUTOCOMMIT_COMMAND_IDS", 
    "_BASE_CMD_IDS", 
    "_BASE_COMMAND_IDS", 
    "_CANCEL_REPLY_ID", 
    "_CLEAR_CHAT_COMMANDS_ID", 
    "_ENEMY_TARGET_CMD_IDS", 
    "_ENEMY_TARGET_CMD_NAMES", 
    "_GLOBAL_MESSAGE_IDS", 
    "_LOCATION_COMMAND_IDS", 
    "_MINIMAP_CMD_IDS", 
    "_MINIMAP_CMD_NAMES", 
    "_MUTED_MESSAGE_IDS", 
    "_MUTE_MESSAGE_NAMES", 
    "_OBJECTIVE_CMD_IDS", 
    "_OutCmdDecorator", 
    "_PRIVATE_CMD_IDS", 
    "_PRIVATE_CMD_NAMES", 
    "_PUBLIC_CMD_IDS", 
    "_PUBLIC_CMD_NAMES", 
    "_REPLY_ID", 
    "_ReceivedCmdDecorator", 
    "_SHOW_MARKER_CMD_IDS", 
    "_SHOW_MARKER_CMD_NAMES", 
    "_SPG_AIM_CMD_IDS", 
    "_SPG_AIM_CMD_NAMES", 
    "_SUPPORTING_ALLY_ID", 
    "_TARGETED_CMD_IDS", 
    "_TARGET_POINT_IDS", 
    "_TEMPORARY_STICKY_IDS", 
    "_TEMPORARY_STICKY_NAMES", 
    "_VEHICLE_COMMAND_IDS", 
    "_VEHICLE_COMMAND_NAMES", 
    "absolute_import", 
    "backport", 
    "cmd", 
    "cmdID", 
    "cmdName", 
    "dependency", 
    "escapeSmileys", 
    "g_settings", 
    "getClientID4BattleChannel", 
    "messageArgs", 
    "struct", 
    "unicode"
  ]
}

### messenger.proto.bw_chat2.battle_chat_cmd.BATTLE_CHANNEL

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "ALL", 
    "COMMON", 
    "NAMES", 
    "REQUIRED", 
    "SQUAD", 
    "TEAM", 
    "_ITEM", 
    "isInitialized"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### messenger.proto.bw_chat2.battle_chat_cmd.BATTLE_CHANNEL.isInitialized

- Kind: method
- Signature: (cls, mask)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw_chat2.battle_chat_cmd.BATTLE_CHANNEL"
}

### messenger.proto.bw_chat2.battle_chat_cmd.BATTLE_CHAT_COMMAND_NAMES

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 67, 
  "attribute_names": [
    "AFFIRMATIVE", 
    "ATTACKING_BASE", 
    "ATTACKING_ENEMY", 
    "ATTACKING_ENEMY_WITH_SPG", 
    "ATTACKING_OBJECTIVE", 
    "ATTACK_BASE", 
    "ATTACK_ENEMY", 
    "ATTACK_OBJECTIVE", 
    "ATTENTION_TO_POSITION", 
    "CANCEL_REPLY", 
    "CLEAR_CHAT_COMMANDS", 
    "COMMENDATION", 
    "CONFIRM", 
    "DEFENDING_BASE", 
    "DEFENDING_OBJECTIVE", 
    "DEFEND_BASE", 
    "DEFEND_OBJECTIVE", 
    "EPIC_GLOBAL_CENTER", 
    "EPIC_GLOBAL_EAST", 
    "EPIC_GLOBAL_HQ_ATK", 
    "EPIC_GLOBAL_HQ_DEF", 
    "EPIC_GLOBAL_SAVE_TANKS_ATK", 
    "EPIC_GLOBAL_SAVE_TANKS_DEF", 
    "EPIC_GLOBAL_TIME_ATK", 
    "EPIC_GLOBAL_TIME_DEF", 
    "EPIC_GLOBAL_WEST", 
    "EVENT_CHAT_1", 
    "EVENT_CHAT_1_EX", 
    "EVENT_CHAT_2", 
    "EVENT_CHAT_2_EX", 
    "EVENT_CHAT_3", 
    "EVENT_CHAT_3_EX", 
    "EVENT_CHAT_4", 
    "EVENT_CHAT_4_EX", 
    "EVENT_CHAT_5", 
    "EVENT_CHAT_5_EX", 
    "EVENT_CHAT_6", 
    "EVENT_CHAT_6_EX", 
    "EVENT_CHAT_7", 
    "EVENT_CHAT_7_EX", 
    "FLAG_POINT", 
    "GOING_THERE", 
    "HELPME", 
    "MOVE_TO_TARGET_POINT", 
    "MOVING_TO_TARGET_POINT", 
    "NAVIGATION_POINT", 
    "NEGATIVE", 
    "OVERHEATEDGUN", 
    "POSITIVE", 
    "PREBATTLE_WAYPOINT", 
    "RELOADINGGUN", 
    "RELOADING_CASSETE", 
    "RELOADING_READY", 
    "RELOADING_READY_CASSETE", 
    "RELOADING_UNAVAILABLE", 
    "REPLY", 
    "SHOOTING_POINT", 
    "SOS", 
    "SPG_AIM_AREA", 
    "SUPPORTING_ALLY", 
    "THANKS", 
    "TURNBACK", 
    "VEHICLE_SPOTPOINT"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### messenger.proto.bw_chat2.battle_chat_cmd.BattleCommandFactory

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 15, 
  "attribute_names": [
    "create4Reload", 
    "createByAction", 
    "createByBaseIndexAndName", 
    "createByGlobalMsgName", 
    "createByName", 
    "createByNameTarget", 
    "createByObjectiveIndex", 
    "createByPosition", 
    "createCancelReplyByName", 
    "createClearChatCommandsFromTarget", 
    "createReplyByName", 
    "createSPGAimTargetCommand", 
    "getEnemyTargetCommandsIDs"
  ], 
  "bases": [
    "messenger.proto.interfaces.IBattleCommandFactory"
  ]
}

### messenger.proto.bw_chat2.battle_chat_cmd.BattleCommandFactory.create4Reload

- Kind: method
- Signature: (self, isCassetteClip, timeLeft, quantity)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw_chat2.battle_chat_cmd.BattleCommandFactory"
}

### messenger.proto.bw_chat2.battle_chat_cmd.BattleCommandFactory.createByAction

- Kind: method
- Signature: (actionID, args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw_chat2.battle_chat_cmd.BattleCommandFactory"
}

### messenger.proto.bw_chat2.battle_chat_cmd.BattleCommandFactory.createByBaseIndexAndName

- Kind: method
- Signature: (self, pointID, commandName, baseName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw_chat2.battle_chat_cmd.BattleCommandFactory"
}

### messenger.proto.bw_chat2.battle_chat_cmd.BattleCommandFactory.createByGlobalMsgName

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw_chat2.battle_chat_cmd.BattleCommandFactory"
}

### messenger.proto.bw_chat2.battle_chat_cmd.BattleCommandFactory.createByName

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw_chat2.battle_chat_cmd.BattleCommandFactory"
}

### messenger.proto.bw_chat2.battle_chat_cmd.BattleCommandFactory.createByNameTarget

- Kind: method
- Signature: (self, name, targetID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw_chat2.battle_chat_cmd.BattleCommandFactory"
}

### messenger.proto.bw_chat2.battle_chat_cmd.BattleCommandFactory.createByObjectiveIndex

- Kind: method
- Signature: (self, idx, isAtk, actionName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw_chat2.battle_chat_cmd.BattleCommandFactory"
}

### messenger.proto.bw_chat2.battle_chat_cmd.BattleCommandFactory.createByPosition

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw_chat2.battle_chat_cmd.BattleCommandFactory"
}

### messenger.proto.bw_chat2.battle_chat_cmd.BattleCommandFactory.createCancelReplyByName

- Kind: method
- Signature: (self, replyID, replyType, replierID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw_chat2.battle_chat_cmd.BattleCommandFactory"
}

### messenger.proto.bw_chat2.battle_chat_cmd.BattleCommandFactory.createClearChatCommandsFromTarget

- Kind: method
- Signature: (self, targetID, targetMarkerType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw_chat2.battle_chat_cmd.BattleCommandFactory"
}

### messenger.proto.bw_chat2.battle_chat_cmd.BattleCommandFactory.createReplyByName

- Kind: method
- Signature: (self, replyID, replyType, replierID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw_chat2.battle_chat_cmd.BattleCommandFactory"
}

### messenger.proto.bw_chat2.battle_chat_cmd.BattleCommandFactory.createSPGAimTargetCommand

- Kind: method
- Signature: (self, targetID, reloadTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw_chat2.battle_chat_cmd.BattleCommandFactory"
}

### messenger.proto.bw_chat2.battle_chat_cmd.BattleCommandFactory.getEnemyTargetCommandsIDs

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw_chat2.battle_chat_cmd.BattleCommandFactory"
}

### messenger.proto.bw_chat2.battle_chat_cmd.CommendationsState

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 28, 
  "attribute_names": [
    "MUTUAL", 
    "RECEIVED", 
    "SENT", 
    "UNSENT", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_transitionStateOnReceive", 
    "_transitionStateOnSend", 
    "_value2member_map_", 
    "canSend", 
    "isReceived", 
    "isSent", 
    "transition"
  ], 
  "bases": [
    "enum.IntEnum"
  ]
}

### messenger.proto.bw_chat2.battle_chat_cmd.CommendationsState._transitionStateOnReceive

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw_chat2.battle_chat_cmd.CommendationsState"
}

### messenger.proto.bw_chat2.battle_chat_cmd.CommendationsState._transitionStateOnSend

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw_chat2.battle_chat_cmd.CommendationsState"
}

### messenger.proto.bw_chat2.battle_chat_cmd.CommendationsState.canSend

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw_chat2.battle_chat_cmd.CommendationsState"
}

### messenger.proto.bw_chat2.battle_chat_cmd.CommendationsState.isReceived

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger.proto.bw_chat2.battle_chat_cmd.CommendationsState"
}

### messenger.proto.bw_chat2.battle_chat_cmd.CommendationsState.isSent

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger.proto.bw_chat2.battle_chat_cmd.CommendationsState"
}

### messenger.proto.bw_chat2.battle_chat_cmd.CommendationsState.transition

- Kind: method
- Signature: (self, isSender)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw_chat2.battle_chat_cmd.CommendationsState"
}

### messenger.proto.bw_chat2.battle_chat_cmd.IBattleCommandFactory

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
  "attribute_names": [
    "create4Reload", 
    "createByBaseIndexAndName", 
    "createByName", 
    "createByNameTarget", 
    "createByObjectiveIndex", 
    "createByPosition", 
    "createCancelReplyByName", 
    "createClearChatCommandsFromTarget", 
    "createReplyByName"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### messenger.proto.bw_chat2.battle_chat_cmd.IBattleCommandFactory.create4Reload

- Kind: method
- Signature: (self, isCassetteClip, timeLeft, quantity)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw_chat2.battle_chat_cmd.IBattleCommandFactory"
}

### messenger.proto.bw_chat2.battle_chat_cmd.IBattleCommandFactory.createByBaseIndexAndName

- Kind: method
- Signature: (self, pointID, commandName, baseName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw_chat2.battle_chat_cmd.IBattleCommandFactory"
}

### messenger.proto.bw_chat2.battle_chat_cmd.IBattleCommandFactory.createByName

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw_chat2.battle_chat_cmd.IBattleCommandFactory"
}

### messenger.proto.bw_chat2.battle_chat_cmd.IBattleCommandFactory.createByNameTarget

- Kind: method
- Signature: (self, name, targetID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw_chat2.battle_chat_cmd.IBattleCommandFactory"
}

### messenger.proto.bw_chat2.battle_chat_cmd.IBattleCommandFactory.createByObjectiveIndex

- Kind: method
- Signature: (self, idx, isAtk, actionName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw_chat2.battle_chat_cmd.IBattleCommandFactory"
}

### messenger.proto.bw_chat2.battle_chat_cmd.IBattleCommandFactory.createByPosition

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw_chat2.battle_chat_cmd.IBattleCommandFactory"
}

### messenger.proto.bw_chat2.battle_chat_cmd.IBattleCommandFactory.createCancelReplyByName

- Kind: method
- Signature: (self, replyID, replyType, replierID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw_chat2.battle_chat_cmd.IBattleCommandFactory"
}

### messenger.proto.bw_chat2.battle_chat_cmd.IBattleCommandFactory.createClearChatCommandsFromTarget

- Kind: method
- Signature: (self, targetID, targetMarkerType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw_chat2.battle_chat_cmd.IBattleCommandFactory"
}

### messenger.proto.bw_chat2.battle_chat_cmd.IBattleCommandFactory.createReplyByName

- Kind: method
- Signature: (self, replyID, replyType, replierID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw_chat2.battle_chat_cmd.IBattleCommandFactory"
}

### messenger.proto.bw_chat2.battle_chat_cmd.IBattleSessionProvider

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

### messenger.proto.bw_chat2.battle_chat_cmd.IBattleSessionProvider.addArenaCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw_chat2.battle_chat_cmd.IBattleSessionProvider"
}

### messenger.proto.bw_chat2.battle_chat_cmd.IBattleSessionProvider.addHitDirection

- Kind: method
- Signature: (self, hitDirYaw, attackerID, damage, isBlocked, critFlags, isHighExplosive, damagedID, attackReasonID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw_chat2.battle_chat_cmd.IBattleSessionProvider"
}

### messenger.proto.bw_chat2.battle_chat_cmd.IBattleSessionProvider.addViewComponent

- Kind: method
- Signature: (self, componentID, component, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw_chat2.battle_chat_cmd.IBattleSessionProvider"
}

### messenger.proto.bw_chat2.battle_chat_cmd.IBattleSessionProvider.arenaVisitor

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger.proto.bw_chat2.battle_chat_cmd.IBattleSessionProvider"
}

### messenger.proto.bw_chat2.battle_chat_cmd.IBattleSessionProvider.battleCache

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger.proto.bw_chat2.battle_chat_cmd.IBattleSessionProvider"
}

### messenger.proto.bw_chat2.battle_chat_cmd.IBattleSessionProvider.dynamic

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger.proto.bw_chat2.battle_chat_cmd.IBattleSessionProvider"
}

### messenger.proto.bw_chat2.battle_chat_cmd.IBattleSessionProvider.exit

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw_chat2.battle_chat_cmd.IBattleSessionProvider"
}

### messenger.proto.bw_chat2.battle_chat_cmd.IBattleSessionProvider.getArenaDP

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw_chat2.battle_chat_cmd.IBattleSessionProvider"
}

### messenger.proto.bw_chat2.battle_chat_cmd.IBattleSessionProvider.getCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw_chat2.battle_chat_cmd.IBattleSessionProvider"
}

### messenger.proto.bw_chat2.battle_chat_cmd.IBattleSessionProvider.getExitResult

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw_chat2.battle_chat_cmd.IBattleSessionProvider"
}

### messenger.proto.bw_chat2.battle_chat_cmd.IBattleSessionProvider.handleContexChatCommand

- Kind: method
- Signature: (self, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw_chat2.battle_chat_cmd.IBattleSessionProvider"
}

### messenger.proto.bw_chat2.battle_chat_cmd.IBattleSessionProvider.handleShortcutChatCommand

- Kind: method
- Signature: (self, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw_chat2.battle_chat_cmd.IBattleSessionProvider"
}

### messenger.proto.bw_chat2.battle_chat_cmd.IBattleSessionProvider.invalidateVehicleState

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw_chat2.battle_chat_cmd.IBattleSessionProvider"
}

### messenger.proto.bw_chat2.battle_chat_cmd.IBattleSessionProvider.invitations

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger.proto.bw_chat2.battle_chat_cmd.IBattleSessionProvider"
}

### messenger.proto.bw_chat2.battle_chat_cmd.IBattleSessionProvider.isReplayPlaying

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger.proto.bw_chat2.battle_chat_cmd.IBattleSessionProvider"
}

### messenger.proto.bw_chat2.battle_chat_cmd.IBattleSessionProvider.movingToRespawnBase

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw_chat2.battle_chat_cmd.IBattleSessionProvider"
}

### messenger.proto.bw_chat2.battle_chat_cmd.IBattleSessionProvider.registerViewComponents

- Kind: method
- Signature: (self, *data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw_chat2.battle_chat_cmd.IBattleSessionProvider"
}

### messenger.proto.bw_chat2.battle_chat_cmd.IBattleSessionProvider.registerViewComponentsCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw_chat2.battle_chat_cmd.IBattleSessionProvider"
}

### messenger.proto.bw_chat2.battle_chat_cmd.IBattleSessionProvider.removeArenaCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw_chat2.battle_chat_cmd.IBattleSessionProvider"
}

### messenger.proto.bw_chat2.battle_chat_cmd.IBattleSessionProvider.removeViewComponent

- Kind: method
- Signature: (self, componentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw_chat2.battle_chat_cmd.IBattleSessionProvider"
}

### messenger.proto.bw_chat2.battle_chat_cmd.IBattleSessionProvider.repairPointAction

- Kind: method
- Signature: (self, repairPointIndex, action, nextActionTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw_chat2.battle_chat_cmd.IBattleSessionProvider"
}

### messenger.proto.bw_chat2.battle_chat_cmd.IBattleSessionProvider.sendRequest

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw_chat2.battle_chat_cmd.IBattleSessionProvider"
}

### messenger.proto.bw_chat2.battle_chat_cmd.IBattleSessionProvider.setPlayerVehicle

- Kind: method
- Signature: (self, vID, vDesc)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw_chat2.battle_chat_cmd.IBattleSessionProvider"
}

### messenger.proto.bw_chat2.battle_chat_cmd.IBattleSessionProvider.setVehicleHealth

- Kind: method
- Signature: (self, isPlayerVehicle, vehicleID, newHealth, attackerID, attackReasonID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw_chat2.battle_chat_cmd.IBattleSessionProvider"
}

### messenger.proto.bw_chat2.battle_chat_cmd.IBattleSessionProvider.shared

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger.proto.bw_chat2.battle_chat_cmd.IBattleSessionProvider"
}

### messenger.proto.bw_chat2.battle_chat_cmd.IBattleSessionProvider.start

- Kind: method
- Signature: (self, setup)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw_chat2.battle_chat_cmd.IBattleSessionProvider"
}

### messenger.proto.bw_chat2.battle_chat_cmd.IBattleSessionProvider.startVehicleVisual

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw_chat2.battle_chat_cmd.IBattleSessionProvider"
}

### messenger.proto.bw_chat2.battle_chat_cmd.IBattleSessionProvider.stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw_chat2.battle_chat_cmd.IBattleSessionProvider"
}

### messenger.proto.bw_chat2.battle_chat_cmd.IBattleSessionProvider.stopVehicleVisual

- Kind: method
- Signature: (self, vehicleID, isPlayerVehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw_chat2.battle_chat_cmd.IBattleSessionProvider"
}

### messenger.proto.bw_chat2.battle_chat_cmd.IBattleSessionProvider.switchToPostmortem

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw_chat2.battle_chat_cmd.IBattleSessionProvider"
}

### messenger.proto.bw_chat2.battle_chat_cmd.IBattleSessionProvider.switchVehicle

- Kind: method
- Signature: (self, vehicleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw_chat2.battle_chat_cmd.IBattleSessionProvider"
}

### messenger.proto.bw_chat2.battle_chat_cmd.IBattleSessionProvider.updateAvatarPrivateStats

- Kind: method
- Signature: (self, stats)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw_chat2.battle_chat_cmd.IBattleSessionProvider"
}

### messenger.proto.bw_chat2.battle_chat_cmd.IBattleSessionProvider.updateObservedVehicleData

- Kind: method
- Signature: (self, vID, extraData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw_chat2.battle_chat_cmd.IBattleSessionProvider"
}

### messenger.proto.bw_chat2.battle_chat_cmd.IBattleSessionProvider.updateVehicleEffects

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw_chat2.battle_chat_cmd.IBattleSessionProvider"
}

### messenger.proto.bw_chat2.battle_chat_cmd.IBattleSessionProvider.updateVehicleQuickShellChanger

- Kind: method
- Signature: (self, isActive)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw_chat2.battle_chat_cmd.IBattleSessionProvider"
}

### messenger.proto.bw_chat2.battle_chat_cmd.LOG_ERROR

- Kind: function
- Signature: (msg, *kargs, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### messenger.proto.bw_chat2.battle_chat_cmd.OutChatCommand

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [], 
  "bases": [
    "messenger.proto.entities._ChatCommand"
  ]
}

### messenger.proto.bw_chat2.battle_chat_cmd.PROTO_TYPE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "BW", 
    "BW_CHAT2", 
    "MIGRATION", 
    "XMPP"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### messenger.proto.bw_chat2.battle_chat_cmd.ReceivedBattleChatCommand

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 29, 
  "attribute_names": [
    "_getCommandSenderVehMarker", 
    "_getCommandVehMarker", 
    "_getSoundNotification", 
    "getCellIndex", 
    "getCommandText", 
    "getCommandType", 
    "getFirstTargetID", 
    "getPosition3D", 
    "getSecondTargetID", 
    "getSenderID", 
    "getSenderVehMarker", 
    "getSoundEventName", 
    "getVehMarker", 
    "getVehMarkers", 
    "hasTarget", 
    "isIgnored", 
    "isMsgOnMarker", 
    "isOnMinimap", 
    "isPrivate", 
    "isPublic", 
    "isReceiver", 
    "isSender", 
    "messageOnMarker", 
    "showMarkerForReceiver", 
    "usersStorage"
  ], 
  "bases": [
    "messenger.proto.entities._ChatCommand"
  ]
}

### messenger.proto.bw_chat2.battle_chat_cmd.ReceivedBattleChatCommand._getCommandSenderVehMarker

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw_chat2.battle_chat_cmd.ReceivedBattleChatCommand"
}

### messenger.proto.bw_chat2.battle_chat_cmd.ReceivedBattleChatCommand._getCommandVehMarker

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw_chat2.battle_chat_cmd.ReceivedBattleChatCommand"
}

### messenger.proto.bw_chat2.battle_chat_cmd.ReceivedBattleChatCommand._getSoundNotification

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw_chat2.battle_chat_cmd.ReceivedBattleChatCommand"
}

### messenger.proto.bw_chat2.battle_chat_cmd.ReceivedBattleChatCommand.getCellIndex

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw_chat2.battle_chat_cmd.ReceivedBattleChatCommand"
}

### messenger.proto.bw_chat2.battle_chat_cmd.ReceivedBattleChatCommand.getCommandText

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw_chat2.battle_chat_cmd.ReceivedBattleChatCommand"
}

### messenger.proto.bw_chat2.battle_chat_cmd.ReceivedBattleChatCommand.getCommandType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw_chat2.battle_chat_cmd.ReceivedBattleChatCommand"
}

### messenger.proto.bw_chat2.battle_chat_cmd.ReceivedBattleChatCommand.getFirstTargetID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw_chat2.battle_chat_cmd.ReceivedBattleChatCommand"
}

### messenger.proto.bw_chat2.battle_chat_cmd.ReceivedBattleChatCommand.getPosition3D

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw_chat2.battle_chat_cmd.ReceivedBattleChatCommand"
}

### messenger.proto.bw_chat2.battle_chat_cmd.ReceivedBattleChatCommand.getSecondTargetID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw_chat2.battle_chat_cmd.ReceivedBattleChatCommand"
}

### messenger.proto.bw_chat2.battle_chat_cmd.ReceivedBattleChatCommand.getSenderID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw_chat2.battle_chat_cmd.ReceivedBattleChatCommand"
}

### messenger.proto.bw_chat2.battle_chat_cmd.ReceivedBattleChatCommand.getSenderVehMarker

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw_chat2.battle_chat_cmd.ReceivedBattleChatCommand"
}

### messenger.proto.bw_chat2.battle_chat_cmd.ReceivedBattleChatCommand.getSoundEventName

- Kind: method
- Signature: (self, useSoundNotification)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw_chat2.battle_chat_cmd.ReceivedBattleChatCommand"
}

### messenger.proto.bw_chat2.battle_chat_cmd.ReceivedBattleChatCommand.getVehMarker

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw_chat2.battle_chat_cmd.ReceivedBattleChatCommand"
}

### messenger.proto.bw_chat2.battle_chat_cmd.ReceivedBattleChatCommand.getVehMarkers

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw_chat2.battle_chat_cmd.ReceivedBattleChatCommand"
}

### messenger.proto.bw_chat2.battle_chat_cmd.ReceivedBattleChatCommand.hasTarget

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw_chat2.battle_chat_cmd.ReceivedBattleChatCommand"
}

### messenger.proto.bw_chat2.battle_chat_cmd.ReceivedBattleChatCommand.isIgnored

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw_chat2.battle_chat_cmd.ReceivedBattleChatCommand"
}

### messenger.proto.bw_chat2.battle_chat_cmd.ReceivedBattleChatCommand.isMsgOnMarker

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw_chat2.battle_chat_cmd.ReceivedBattleChatCommand"
}

### messenger.proto.bw_chat2.battle_chat_cmd.ReceivedBattleChatCommand.isOnMinimap

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw_chat2.battle_chat_cmd.ReceivedBattleChatCommand"
}

### messenger.proto.bw_chat2.battle_chat_cmd.ReceivedBattleChatCommand.isPrivate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw_chat2.battle_chat_cmd.ReceivedBattleChatCommand"
}

### messenger.proto.bw_chat2.battle_chat_cmd.ReceivedBattleChatCommand.isPublic

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw_chat2.battle_chat_cmd.ReceivedBattleChatCommand"
}

### messenger.proto.bw_chat2.battle_chat_cmd.ReceivedBattleChatCommand.isReceiver

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw_chat2.battle_chat_cmd.ReceivedBattleChatCommand"
}

### messenger.proto.bw_chat2.battle_chat_cmd.ReceivedBattleChatCommand.isSender

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw_chat2.battle_chat_cmd.ReceivedBattleChatCommand"
}

### messenger.proto.bw_chat2.battle_chat_cmd.ReceivedBattleChatCommand.messageOnMarker

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw_chat2.battle_chat_cmd.ReceivedBattleChatCommand"
}

### messenger.proto.bw_chat2.battle_chat_cmd.ReceivedBattleChatCommand.showMarkerForReceiver

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw_chat2.battle_chat_cmd.ReceivedBattleChatCommand"
}

### messenger.proto.bw_chat2.battle_chat_cmd.TYPE_CHECKING

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.bool"
}

### messenger.proto.bw_chat2.battle_chat_cmd._ACTIONS

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 34, 
  "attribute_names": [
    "BROADCAST_BATTLE_MESSAGE", 
    "BROADCAST_UNIT_MESSAGE", 
    "CUSTOM_ACTION_ID", 
    "DEINIT_BATTLE_CHAT", 
    "DEINIT_UNIT_CHAT", 
    "ENTER_VOIP_CHANNEL", 
    "FIND_USERS_BY_NAME", 
    "GET_VOIP_CREDENTIALS", 
    "INIT_BATTLE_CHAT", 
    "INIT_UNIT_CHAT", 
    "LEAVE_VOIP_CHANNEL", 
    "LOG_VIVOX_LOGIN", 
    "ON_BATTLE_MESSAGE_BROADCAST", 
    "ON_UNIT_MESSAGE_BROADCAST", 
    "REINIT_BATTLE_CHAT", 
    "RESPONSE_FAILURE", 
    "RESPONSE_SUCCESS", 
    "_ADMIN_COMMAND_START_ID", 
    "_BATTLE_ACTION_END_ID", 
    "_BATTLE_ACTION_START_ID", 
    "_BATTLE_CHAT_COMMAND_START_ID", 
    "_UNIT_ACTION_END_ID", 
    "_UNIT_ACTION_START_ID", 
    "_UNIT_COMMAND_START_ID", 
    "adminChatCommandFromActionID", 
    "battleChatCommandFromActionID", 
    "getActionName", 
    "isBattleChatAction", 
    "isChatActionSusceptibleToBan", 
    "isRateLimitedBroadcastFromClient", 
    "isUnitChatAction", 
    "unitChatCommandFromActionID"
  ], 
  "bases": []
}

### messenger.proto.bw_chat2.battle_chat_cmd._ACTIONS.adminChatCommandFromActionID

- Kind: method
- Signature: (actionID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw_chat2.battle_chat_cmd._ACTIONS"
}

### messenger.proto.bw_chat2.battle_chat_cmd._ACTIONS.battleChatCommandFromActionID

- Kind: method
- Signature: (actionID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw_chat2.battle_chat_cmd._ACTIONS"
}

### messenger.proto.bw_chat2.battle_chat_cmd._ACTIONS.getActionName

- Kind: method
- Signature: (actionID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw_chat2.battle_chat_cmd._ACTIONS"
}

### messenger.proto.bw_chat2.battle_chat_cmd._ACTIONS.isBattleChatAction

- Kind: method
- Signature: (actionID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw_chat2.battle_chat_cmd._ACTIONS"
}

### messenger.proto.bw_chat2.battle_chat_cmd._ACTIONS.isChatActionSusceptibleToBan

- Kind: method
- Signature: (actionID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw_chat2.battle_chat_cmd._ACTIONS"
}

### messenger.proto.bw_chat2.battle_chat_cmd._ACTIONS.isRateLimitedBroadcastFromClient

- Kind: method
- Signature: (actionID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw_chat2.battle_chat_cmd._ACTIONS"
}

### messenger.proto.bw_chat2.battle_chat_cmd._ACTIONS.isUnitChatAction

- Kind: method
- Signature: (actionID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw_chat2.battle_chat_cmd._ACTIONS"
}

### messenger.proto.bw_chat2.battle_chat_cmd._ACTIONS.unitChatCommandFromActionID

- Kind: method
- Signature: (actionID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw_chat2.battle_chat_cmd._ACTIONS"
}

### messenger.proto.bw_chat2.battle_chat_cmd._CANCEL_REPLY_ID

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### messenger.proto.bw_chat2.battle_chat_cmd._CLEAR_CHAT_COMMANDS_ID

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### messenger.proto.bw_chat2.battle_chat_cmd._OutCmdDecorator

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "_name", 
    "getCommand", 
    "getID", 
    "getProtoType", 
    "getTargetID", 
    "isEnemyTarget", 
    "isServerCommand"
  ], 
  "bases": [
    "messenger.proto.entities.OutChatCommand"
  ]
}

### messenger.proto.bw_chat2.battle_chat_cmd._OutCmdDecorator.getCommand

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw_chat2.battle_chat_cmd._OutCmdDecorator"
}

### messenger.proto.bw_chat2.battle_chat_cmd._OutCmdDecorator.getID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw_chat2.battle_chat_cmd._OutCmdDecorator"
}

### messenger.proto.bw_chat2.battle_chat_cmd._OutCmdDecorator.getProtoType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw_chat2.battle_chat_cmd._OutCmdDecorator"
}

### messenger.proto.bw_chat2.battle_chat_cmd._OutCmdDecorator.getTargetID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw_chat2.battle_chat_cmd._OutCmdDecorator"
}

### messenger.proto.bw_chat2.battle_chat_cmd._OutCmdDecorator.isEnemyTarget

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw_chat2.battle_chat_cmd._OutCmdDecorator"
}

### messenger.proto.bw_chat2.battle_chat_cmd._OutCmdDecorator.isServerCommand

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw_chat2.battle_chat_cmd._OutCmdDecorator"
}

### messenger.proto.bw_chat2.battle_chat_cmd._REPLY_ID

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### messenger.proto.bw_chat2.battle_chat_cmd._ReceivedCmdDecorator

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 55, 
  "attribute_names": [
    "_LOCALE_RESOURCE", 
    "_ReceivedCmdDecorator__isSilentMode", 
    "_commandID", 
    "_getCommandSenderVehMarker", 
    "_getCommandVehMarker", 
    "_getSoundNotification", 
    "_getTarget", 
    "_handleBaseRelatedCommand", 
    "_handleHasTarget", 
    "_handleLocationRelatedCommand", 
    "_handleOnMinimap", 
    "getCellIndex", 
    "getCommandData", 
    "getCommandText", 
    "getCommendationState", 
    "getFirstTargetID", 
    "getID", 
    "getMarkedBase", 
    "getMarkedObjective", 
    "getMarkedPosition", 
    "getProtoType", 
    "getRepliedToChatCommand", 
    "getSecondTargetID", 
    "getSenderID", 
    "getSenderVehID", 
    "hasNoChatMessage", 
    "hasTarget", 
    "isAutoCommit", 
    "isBaseRelatedCommand", 
    "isCancelReply", 
    "isClearChatCommand", 
    "isEpicGlobalMessage", 
    "isInSilentMode", 
    "isLocationRelatedCommand", 
    "isMarkedObjective", 
    "isMsgOnMarker", 
    "isMuteTypeMessage", 
    "isOnMinimap", 
    "isPrivate", 
    "isPublic", 
    "isReceiver", 
    "isReply", 
    "isSPGAimCommand", 
    "isServerCommand", 
    "isTargetPointCommand", 
    "isTemporarySticky", 
    "isVehicleRelatedCommand", 
    "messageOnMarker", 
    "sessionProvider", 
    "setSilentMode", 
    "showMarkerForReceiver"
  ], 
  "bases": [
    "messenger.proto.entities.ReceivedBattleChatCommand"
  ]
}

### messenger.proto.bw_chat2.battle_chat_cmd._ReceivedCmdDecorator._getCommandSenderVehMarker

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw_chat2.battle_chat_cmd._ReceivedCmdDecorator"
}

### messenger.proto.bw_chat2.battle_chat_cmd._ReceivedCmdDecorator._getCommandVehMarker

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw_chat2.battle_chat_cmd._ReceivedCmdDecorator"
}

### messenger.proto.bw_chat2.battle_chat_cmd._ReceivedCmdDecorator._getSoundNotification

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw_chat2.battle_chat_cmd._ReceivedCmdDecorator"
}

### messenger.proto.bw_chat2.battle_chat_cmd._ReceivedCmdDecorator._getTarget

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw_chat2.battle_chat_cmd._ReceivedCmdDecorator"
}

### messenger.proto.bw_chat2.battle_chat_cmd._ReceivedCmdDecorator._handleBaseRelatedCommand

- Kind: method
- Signature: (self, msgKey)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw_chat2.battle_chat_cmd._ReceivedCmdDecorator"
}

### messenger.proto.bw_chat2.battle_chat_cmd._ReceivedCmdDecorator._handleHasTarget

- Kind: method
- Signature: (self, msgKey)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw_chat2.battle_chat_cmd._ReceivedCmdDecorator"
}

### messenger.proto.bw_chat2.battle_chat_cmd._ReceivedCmdDecorator._handleLocationRelatedCommand

- Kind: method
- Signature: (self, msgKey)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw_chat2.battle_chat_cmd._ReceivedCmdDecorator"
}

### messenger.proto.bw_chat2.battle_chat_cmd._ReceivedCmdDecorator._handleOnMinimap

- Kind: method
- Signature: (self, msgKey)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw_chat2.battle_chat_cmd._ReceivedCmdDecorator"
}

### messenger.proto.bw_chat2.battle_chat_cmd._ReceivedCmdDecorator.getCellIndex

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw_chat2.battle_chat_cmd._ReceivedCmdDecorator"
}

### messenger.proto.bw_chat2.battle_chat_cmd._ReceivedCmdDecorator.getCommandData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw_chat2.battle_chat_cmd._ReceivedCmdDecorator"
}

### messenger.proto.bw_chat2.battle_chat_cmd._ReceivedCmdDecorator.getCommandText

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw_chat2.battle_chat_cmd._ReceivedCmdDecorator"
}

### messenger.proto.bw_chat2.battle_chat_cmd._ReceivedCmdDecorator.getCommendationState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw_chat2.battle_chat_cmd._ReceivedCmdDecorator"
}

### messenger.proto.bw_chat2.battle_chat_cmd._ReceivedCmdDecorator.getFirstTargetID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw_chat2.battle_chat_cmd._ReceivedCmdDecorator"
}

### messenger.proto.bw_chat2.battle_chat_cmd._ReceivedCmdDecorator.getID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw_chat2.battle_chat_cmd._ReceivedCmdDecorator"
}

### messenger.proto.bw_chat2.battle_chat_cmd._ReceivedCmdDecorator.getMarkedBase

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw_chat2.battle_chat_cmd._ReceivedCmdDecorator"
}

### messenger.proto.bw_chat2.battle_chat_cmd._ReceivedCmdDecorator.getMarkedObjective

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw_chat2.battle_chat_cmd._ReceivedCmdDecorator"
}

### messenger.proto.bw_chat2.battle_chat_cmd._ReceivedCmdDecorator.getMarkedPosition

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw_chat2.battle_chat_cmd._ReceivedCmdDecorator"
}

### messenger.proto.bw_chat2.battle_chat_cmd._ReceivedCmdDecorator.getProtoType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw_chat2.battle_chat_cmd._ReceivedCmdDecorator"
}

### messenger.proto.bw_chat2.battle_chat_cmd._ReceivedCmdDecorator.getRepliedToChatCommand

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw_chat2.battle_chat_cmd._ReceivedCmdDecorator"
}

### messenger.proto.bw_chat2.battle_chat_cmd._ReceivedCmdDecorator.getSecondTargetID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw_chat2.battle_chat_cmd._ReceivedCmdDecorator"
}

### messenger.proto.bw_chat2.battle_chat_cmd._ReceivedCmdDecorator.getSenderID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw_chat2.battle_chat_cmd._ReceivedCmdDecorator"
}

### messenger.proto.bw_chat2.battle_chat_cmd._ReceivedCmdDecorator.getSenderVehID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw_chat2.battle_chat_cmd._ReceivedCmdDecorator"
}

### messenger.proto.bw_chat2.battle_chat_cmd._ReceivedCmdDecorator.hasNoChatMessage

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw_chat2.battle_chat_cmd._ReceivedCmdDecorator"
}

### messenger.proto.bw_chat2.battle_chat_cmd._ReceivedCmdDecorator.hasTarget

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw_chat2.battle_chat_cmd._ReceivedCmdDecorator"
}

### messenger.proto.bw_chat2.battle_chat_cmd._ReceivedCmdDecorator.isAutoCommit

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw_chat2.battle_chat_cmd._ReceivedCmdDecorator"
}

### messenger.proto.bw_chat2.battle_chat_cmd._ReceivedCmdDecorator.isBaseRelatedCommand

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw_chat2.battle_chat_cmd._ReceivedCmdDecorator"
}

### messenger.proto.bw_chat2.battle_chat_cmd._ReceivedCmdDecorator.isCancelReply

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw_chat2.battle_chat_cmd._ReceivedCmdDecorator"
}

### messenger.proto.bw_chat2.battle_chat_cmd._ReceivedCmdDecorator.isClearChatCommand

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw_chat2.battle_chat_cmd._ReceivedCmdDecorator"
}

### messenger.proto.bw_chat2.battle_chat_cmd._ReceivedCmdDecorator.isEpicGlobalMessage

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw_chat2.battle_chat_cmd._ReceivedCmdDecorator"
}

### messenger.proto.bw_chat2.battle_chat_cmd._ReceivedCmdDecorator.isInSilentMode

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw_chat2.battle_chat_cmd._ReceivedCmdDecorator"
}

### messenger.proto.bw_chat2.battle_chat_cmd._ReceivedCmdDecorator.isLocationRelatedCommand

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw_chat2.battle_chat_cmd._ReceivedCmdDecorator"
}

### messenger.proto.bw_chat2.battle_chat_cmd._ReceivedCmdDecorator.isMarkedObjective

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw_chat2.battle_chat_cmd._ReceivedCmdDecorator"
}

### messenger.proto.bw_chat2.battle_chat_cmd._ReceivedCmdDecorator.isMsgOnMarker

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw_chat2.battle_chat_cmd._ReceivedCmdDecorator"
}

### messenger.proto.bw_chat2.battle_chat_cmd._ReceivedCmdDecorator.isMuteTypeMessage

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw_chat2.battle_chat_cmd._ReceivedCmdDecorator"
}

### messenger.proto.bw_chat2.battle_chat_cmd._ReceivedCmdDecorator.isOnMinimap

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw_chat2.battle_chat_cmd._ReceivedCmdDecorator"
}

### messenger.proto.bw_chat2.battle_chat_cmd._ReceivedCmdDecorator.isPrivate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw_chat2.battle_chat_cmd._ReceivedCmdDecorator"
}

### messenger.proto.bw_chat2.battle_chat_cmd._ReceivedCmdDecorator.isPublic

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw_chat2.battle_chat_cmd._ReceivedCmdDecorator"
}

### messenger.proto.bw_chat2.battle_chat_cmd._ReceivedCmdDecorator.isReceiver

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw_chat2.battle_chat_cmd._ReceivedCmdDecorator"
}

### messenger.proto.bw_chat2.battle_chat_cmd._ReceivedCmdDecorator.isReply

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw_chat2.battle_chat_cmd._ReceivedCmdDecorator"
}

### messenger.proto.bw_chat2.battle_chat_cmd._ReceivedCmdDecorator.isSPGAimCommand

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw_chat2.battle_chat_cmd._ReceivedCmdDecorator"
}

### messenger.proto.bw_chat2.battle_chat_cmd._ReceivedCmdDecorator.isServerCommand

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw_chat2.battle_chat_cmd._ReceivedCmdDecorator"
}

### messenger.proto.bw_chat2.battle_chat_cmd._ReceivedCmdDecorator.isTargetPointCommand

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw_chat2.battle_chat_cmd._ReceivedCmdDecorator"
}

### messenger.proto.bw_chat2.battle_chat_cmd._ReceivedCmdDecorator.isTemporarySticky

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw_chat2.battle_chat_cmd._ReceivedCmdDecorator"
}

### messenger.proto.bw_chat2.battle_chat_cmd._ReceivedCmdDecorator.isVehicleRelatedCommand

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw_chat2.battle_chat_cmd._ReceivedCmdDecorator"
}

### messenger.proto.bw_chat2.battle_chat_cmd._ReceivedCmdDecorator.messageOnMarker

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw_chat2.battle_chat_cmd._ReceivedCmdDecorator"
}

### messenger.proto.bw_chat2.battle_chat_cmd._ReceivedCmdDecorator.setSilentMode

- Kind: method
- Signature: (self, mode)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw_chat2.battle_chat_cmd._ReceivedCmdDecorator"
}

### messenger.proto.bw_chat2.battle_chat_cmd._ReceivedCmdDecorator.showMarkerForReceiver

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw_chat2.battle_chat_cmd._ReceivedCmdDecorator"
}

### messenger.proto.bw_chat2.battle_chat_cmd._SUPPORTING_ALLY_ID

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### messenger.proto.bw_chat2.battle_chat_cmd.cmd

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    {
      "name": "id", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "name", 
      "type": "__builtin__.str"
    }, 
    {
      "name": "cooldownPeriod", 
      "type": "__builtin__.float"
    }, 
    {
      "name": "msgText", 
      "type": "__builtin__.NoneType"
    }, 
    {
      "name": "vehMarker", 
      "type": "__builtin__.NoneType"
    }, 
    {
      "name": "senderVehMarker", 
      "type": "__builtin__.NoneType"
    }, 
    {
      "name": "soundNotification", 
      "type": "__builtin__.str"
    }, 
    {
      "name": "msgOnMarker", 
      "type": "__builtin__.NoneType"
    }, 
    {
      "name": "soundNotificationReply", 
      "type": "__builtin__.str"
    }
  ], 
  "class": "messenger_common_chat2.BattleChatCommand"
}

### messenger.proto.bw_chat2.battle_chat_cmd.cmdID

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### messenger.proto.bw_chat2.battle_chat_cmd.cmdName

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### messenger.proto.bw_chat2.battle_chat_cmd.escapeSmileys

- Kind: function
- Signature: (text)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### messenger.proto.bw_chat2.battle_chat_cmd.getClientID4BattleChannel

- Kind: function
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### messenger.proto.bw_chat2.battle_chat_cmd.messageArgs

- Kind: function
- Signature: (int32Arg1=0, int64Arg1=0, floatArg1=0, strArg1=, strArg2=, int8Arg1=0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### messenger.proto.bw_chat2.battle_chat_cmd.unicode

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

unicode(object='') -> unicode object
unicode(string[, encoding[, errors]]) -> unicode object

Create a new Unicode object from the given encoded string.
encoding defaults to the current default string encoding.
errors can be 'strict', 'replace' or 'ignore' and defaults to 'strict'.

Attributes JSON:
{
  "attribute_count": 66, 
  "attribute_names": [
    "_formatter_field_name_split", 
    "_formatter_parser", 
    "capitalize", 
    "center", 
    "count", 
    "decode", 
    "encode", 
    "endswith", 
    "expandtabs", 
    "find", 
    "format", 
    "index", 
    "isalnum", 
    "isalpha", 
    "isdecimal", 
    "isdigit", 
    "islower", 
    "isnumeric", 
    "isspace", 
    "istitle", 
    "isupper", 
    "join", 
    "ljust", 
    "lower", 
    "lstrip", 
    "partition", 
    "replace", 
    "rfind", 
    "rindex", 
    "rjust", 
    "rpartition", 
    "rsplit", 
    "rstrip", 
    "split", 
    "splitlines", 
    "startswith", 
    "strip", 
    "swapcase", 
    "title", 
    "translate", 
    "upper", 
    "zfill"
  ], 
  "bases": [
    "__builtin__.basestring"
  ]
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- messenger.proto.bw_chat2.battle_chat_cmd.BATTLE_CHANNEL — DECLARES_METHOD → messenger.proto.bw_chat2.battle_chat_cmd.BATTLE_CHANNEL.isInitialized (Runtime class dictionary)
- messenger.proto.bw_chat2.battle_chat_cmd.BATTLE_CHANNEL — INHERITS → __builtin__.object (Runtime class __bases__)
- messenger.proto.bw_chat2.battle_chat_cmd.BATTLE_CHAT_COMMAND_NAMES — INHERITS → __builtin__.object (Runtime class __bases__)
- messenger.proto.bw_chat2.battle_chat_cmd.BattleCommandFactory — DECLARES_METHOD → messenger.proto.bw_chat2.battle_chat_cmd.BattleCommandFactory.create4Reload (Runtime class dictionary)
- messenger.proto.bw_chat2.battle_chat_cmd.BattleCommandFactory — DECLARES_METHOD → messenger.proto.bw_chat2.battle_chat_cmd.BattleCommandFactory.createByAction (Runtime class dictionary)
- messenger.proto.bw_chat2.battle_chat_cmd.BattleCommandFactory — DECLARES_METHOD → messenger.proto.bw_chat2.battle_chat_cmd.BattleCommandFactory.createByBaseIndexAndName (Runtime class dictionary)
- messenger.proto.bw_chat2.battle_chat_cmd.BattleCommandFactory — DECLARES_METHOD → messenger.proto.bw_chat2.battle_chat_cmd.BattleCommandFactory.createByGlobalMsgName (Runtime class dictionary)
- messenger.proto.bw_chat2.battle_chat_cmd.BattleCommandFactory — DECLARES_METHOD → messenger.proto.bw_chat2.battle_chat_cmd.BattleCommandFactory.createByName (Runtime class dictionary)
- messenger.proto.bw_chat2.battle_chat_cmd.BattleCommandFactory — DECLARES_METHOD → messenger.proto.bw_chat2.battle_chat_cmd.BattleCommandFactory.createByNameTarget (Runtime class dictionary)
- messenger.proto.bw_chat2.battle_chat_cmd.BattleCommandFactory — DECLARES_METHOD → messenger.proto.bw_chat2.battle_chat_cmd.BattleCommandFactory.createByObjectiveIndex (Runtime class dictionary)
- messenger.proto.bw_chat2.battle_chat_cmd.BattleCommandFactory — DECLARES_METHOD → messenger.proto.bw_chat2.battle_chat_cmd.BattleCommandFactory.createByPosition (Runtime class dictionary)
- messenger.proto.bw_chat2.battle_chat_cmd.BattleCommandFactory — DECLARES_METHOD → messenger.proto.bw_chat2.battle_chat_cmd.BattleCommandFactory.createCancelReplyByName (Runtime class dictionary)
- messenger.proto.bw_chat2.battle_chat_cmd.BattleCommandFactory — DECLARES_METHOD → messenger.proto.bw_chat2.battle_chat_cmd.BattleCommandFactory.createClearChatCommandsFromTarget (Runtime class dictionary)
- messenger.proto.bw_chat2.battle_chat_cmd.BattleCommandFactory — DECLARES_METHOD → messenger.proto.bw_chat2.battle_chat_cmd.BattleCommandFactory.createReplyByName (Runtime class dictionary)
- messenger.proto.bw_chat2.battle_chat_cmd.BattleCommandFactory — DECLARES_METHOD → messenger.proto.bw_chat2.battle_chat_cmd.BattleCommandFactory.createSPGAimTargetCommand (Runtime class dictionary)
- messenger.proto.bw_chat2.battle_chat_cmd.BattleCommandFactory — DECLARES_METHOD → messenger.proto.bw_chat2.battle_chat_cmd.BattleCommandFactory.getEnemyTargetCommandsIDs (Runtime class dictionary)
- messenger.proto.bw_chat2.battle_chat_cmd.BattleCommandFactory — INHERITS → messenger.proto.interfaces.IBattleCommandFactory (Runtime class __bases__)
- messenger.proto.bw_chat2.battle_chat_cmd.CommendationsState — DECLARES_METHOD → messenger.proto.bw_chat2.battle_chat_cmd.CommendationsState._transitionStateOnReceive (Runtime class dictionary)
- messenger.proto.bw_chat2.battle_chat_cmd.CommendationsState — DECLARES_METHOD → messenger.proto.bw_chat2.battle_chat_cmd.CommendationsState._transitionStateOnSend (Runtime class dictionary)
- messenger.proto.bw_chat2.battle_chat_cmd.CommendationsState — DECLARES_METHOD → messenger.proto.bw_chat2.battle_chat_cmd.CommendationsState.canSend (Runtime class dictionary)
- messenger.proto.bw_chat2.battle_chat_cmd.CommendationsState — DECLARES_METHOD → messenger.proto.bw_chat2.battle_chat_cmd.CommendationsState.transition (Runtime class dictionary)
- messenger.proto.bw_chat2.battle_chat_cmd.CommendationsState — DECLARES_PROPERTY → messenger.proto.bw_chat2.battle_chat_cmd.CommendationsState.isReceived (Runtime property descriptor)
- messenger.proto.bw_chat2.battle_chat_cmd.CommendationsState — DECLARES_PROPERTY → messenger.proto.bw_chat2.battle_chat_cmd.CommendationsState.isSent (Runtime property descriptor)
- messenger.proto.bw_chat2.battle_chat_cmd.CommendationsState — INHERITS → enum.IntEnum (Runtime class __bases__)
- messenger.proto.bw_chat2.battle_chat_cmd.IBattleCommandFactory — DECLARES_METHOD → messenger.proto.bw_chat2.battle_chat_cmd.IBattleCommandFactory.create4Reload (Runtime class dictionary)
- messenger.proto.bw_chat2.battle_chat_cmd.IBattleCommandFactory — DECLARES_METHOD → messenger.proto.bw_chat2.battle_chat_cmd.IBattleCommandFactory.createByBaseIndexAndName (Runtime class dictionary)
- messenger.proto.bw_chat2.battle_chat_cmd.IBattleCommandFactory — DECLARES_METHOD → messenger.proto.bw_chat2.battle_chat_cmd.IBattleCommandFactory.createByName (Runtime class dictionary)
- messenger.proto.bw_chat2.battle_chat_cmd.IBattleCommandFactory — DECLARES_METHOD → messenger.proto.bw_chat2.battle_chat_cmd.IBattleCommandFactory.createByNameTarget (Runtime class dictionary)
- messenger.proto.bw_chat2.battle_chat_cmd.IBattleCommandFactory — DECLARES_METHOD → messenger.proto.bw_chat2.battle_chat_cmd.IBattleCommandFactory.createByObjectiveIndex (Runtime class dictionary)
- messenger.proto.bw_chat2.battle_chat_cmd.IBattleCommandFactory — DECLARES_METHOD → messenger.proto.bw_chat2.battle_chat_cmd.IBattleCommandFactory.createByPosition (Runtime class dictionary)
- messenger.proto.bw_chat2.battle_chat_cmd.IBattleCommandFactory — DECLARES_METHOD → messenger.proto.bw_chat2.battle_chat_cmd.IBattleCommandFactory.createCancelReplyByName (Runtime class dictionary)
- messenger.proto.bw_chat2.battle_chat_cmd.IBattleCommandFactory — DECLARES_METHOD → messenger.proto.bw_chat2.battle_chat_cmd.IBattleCommandFactory.createClearChatCommandsFromTarget (Runtime class dictionary)
- messenger.proto.bw_chat2.battle_chat_cmd.IBattleCommandFactory — DECLARES_METHOD → messenger.proto.bw_chat2.battle_chat_cmd.IBattleCommandFactory.createReplyByName (Runtime class dictionary)
- messenger.proto.bw_chat2.battle_chat_cmd.IBattleCommandFactory — INHERITS → __builtin__.object (Runtime class __bases__)
- messenger.proto.bw_chat2.battle_chat_cmd.IBattleSessionProvider — DECLARES_METHOD → messenger.proto.bw_chat2.battle_chat_cmd.IBattleSessionProvider.addArenaCtrl (Runtime class dictionary)
- messenger.proto.bw_chat2.battle_chat_cmd.IBattleSessionProvider — DECLARES_METHOD → messenger.proto.bw_chat2.battle_chat_cmd.IBattleSessionProvider.addHitDirection (Runtime class dictionary)
- messenger.proto.bw_chat2.battle_chat_cmd.IBattleSessionProvider — DECLARES_METHOD → messenger.proto.bw_chat2.battle_chat_cmd.IBattleSessionProvider.addViewComponent (Runtime class dictionary)
- messenger.proto.bw_chat2.battle_chat_cmd.IBattleSessionProvider — DECLARES_METHOD → messenger.proto.bw_chat2.battle_chat_cmd.IBattleSessionProvider.exit (Runtime class dictionary)
- messenger.proto.bw_chat2.battle_chat_cmd.IBattleSessionProvider — DECLARES_METHOD → messenger.proto.bw_chat2.battle_chat_cmd.IBattleSessionProvider.getArenaDP (Runtime class dictionary)
- messenger.proto.bw_chat2.battle_chat_cmd.IBattleSessionProvider — DECLARES_METHOD → messenger.proto.bw_chat2.battle_chat_cmd.IBattleSessionProvider.getCtx (Runtime class dictionary)
- messenger.proto.bw_chat2.battle_chat_cmd.IBattleSessionProvider — DECLARES_METHOD → messenger.proto.bw_chat2.battle_chat_cmd.IBattleSessionProvider.getExitResult (Runtime class dictionary)
- messenger.proto.bw_chat2.battle_chat_cmd.IBattleSessionProvider — DECLARES_METHOD → messenger.proto.bw_chat2.battle_chat_cmd.IBattleSessionProvider.handleContexChatCommand (Runtime class dictionary)
- messenger.proto.bw_chat2.battle_chat_cmd.IBattleSessionProvider — DECLARES_METHOD → messenger.proto.bw_chat2.battle_chat_cmd.IBattleSessionProvider.handleShortcutChatCommand (Runtime class dictionary)
- messenger.proto.bw_chat2.battle_chat_cmd.IBattleSessionProvider — DECLARES_METHOD → messenger.proto.bw_chat2.battle_chat_cmd.IBattleSessionProvider.invalidateVehicleState (Runtime class dictionary)
- messenger.proto.bw_chat2.battle_chat_cmd.IBattleSessionProvider — DECLARES_METHOD → messenger.proto.bw_chat2.battle_chat_cmd.IBattleSessionProvider.movingToRespawnBase (Runtime class dictionary)
- messenger.proto.bw_chat2.battle_chat_cmd.IBattleSessionProvider — DECLARES_METHOD → messenger.proto.bw_chat2.battle_chat_cmd.IBattleSessionProvider.registerViewComponents (Runtime class dictionary)
- messenger.proto.bw_chat2.battle_chat_cmd.IBattleSessionProvider — DECLARES_METHOD → messenger.proto.bw_chat2.battle_chat_cmd.IBattleSessionProvider.registerViewComponentsCtrl (Runtime class dictionary)
- messenger.proto.bw_chat2.battle_chat_cmd.IBattleSessionProvider — DECLARES_METHOD → messenger.proto.bw_chat2.battle_chat_cmd.IBattleSessionProvider.removeArenaCtrl (Runtime class dictionary)
- messenger.proto.bw_chat2.battle_chat_cmd.IBattleSessionProvider — DECLARES_METHOD → messenger.proto.bw_chat2.battle_chat_cmd.IBattleSessionProvider.removeViewComponent (Runtime class dictionary)
- messenger.proto.bw_chat2.battle_chat_cmd.IBattleSessionProvider — DECLARES_METHOD → messenger.proto.bw_chat2.battle_chat_cmd.IBattleSessionProvider.repairPointAction (Runtime class dictionary)
- messenger.proto.bw_chat2.battle_chat_cmd.IBattleSessionProvider — DECLARES_METHOD → messenger.proto.bw_chat2.battle_chat_cmd.IBattleSessionProvider.sendRequest (Runtime class dictionary)
- messenger.proto.bw_chat2.battle_chat_cmd.IBattleSessionProvider — DECLARES_METHOD → messenger.proto.bw_chat2.battle_chat_cmd.IBattleSessionProvider.setPlayerVehicle (Runtime class dictionary)
- messenger.proto.bw_chat2.battle_chat_cmd.IBattleSessionProvider — DECLARES_METHOD → messenger.proto.bw_chat2.battle_chat_cmd.IBattleSessionProvider.setVehicleHealth (Runtime class dictionary)
- messenger.proto.bw_chat2.battle_chat_cmd.IBattleSessionProvider — DECLARES_METHOD → messenger.proto.bw_chat2.battle_chat_cmd.IBattleSessionProvider.start (Runtime class dictionary)
- messenger.proto.bw_chat2.battle_chat_cmd.IBattleSessionProvider — DECLARES_METHOD → messenger.proto.bw_chat2.battle_chat_cmd.IBattleSessionProvider.startVehicleVisual (Runtime class dictionary)
- messenger.proto.bw_chat2.battle_chat_cmd.IBattleSessionProvider — DECLARES_METHOD → messenger.proto.bw_chat2.battle_chat_cmd.IBattleSessionProvider.stop (Runtime class dictionary)
- messenger.proto.bw_chat2.battle_chat_cmd.IBattleSessionProvider — DECLARES_METHOD → messenger.proto.bw_chat2.battle_chat_cmd.IBattleSessionProvider.stopVehicleVisual (Runtime class dictionary)
- messenger.proto.bw_chat2.battle_chat_cmd.IBattleSessionProvider — DECLARES_METHOD → messenger.proto.bw_chat2.battle_chat_cmd.IBattleSessionProvider.switchToPostmortem (Runtime class dictionary)
- messenger.proto.bw_chat2.battle_chat_cmd.IBattleSessionProvider — DECLARES_METHOD → messenger.proto.bw_chat2.battle_chat_cmd.IBattleSessionProvider.switchVehicle (Runtime class dictionary)
- messenger.proto.bw_chat2.battle_chat_cmd.IBattleSessionProvider — DECLARES_METHOD → messenger.proto.bw_chat2.battle_chat_cmd.IBattleSessionProvider.updateAvatarPrivateStats (Runtime class dictionary)
- messenger.proto.bw_chat2.battle_chat_cmd.IBattleSessionProvider — DECLARES_METHOD → messenger.proto.bw_chat2.battle_chat_cmd.IBattleSessionProvider.updateObservedVehicleData (Runtime class dictionary)
- messenger.proto.bw_chat2.battle_chat_cmd.IBattleSessionProvider — DECLARES_METHOD → messenger.proto.bw_chat2.battle_chat_cmd.IBattleSessionProvider.updateVehicleEffects (Runtime class dictionary)
- messenger.proto.bw_chat2.battle_chat_cmd.IBattleSessionProvider — DECLARES_METHOD → messenger.proto.bw_chat2.battle_chat_cmd.IBattleSessionProvider.updateVehicleQuickShellChanger (Runtime class dictionary)
- messenger.proto.bw_chat2.battle_chat_cmd.IBattleSessionProvider — DECLARES_PROPERTY → messenger.proto.bw_chat2.battle_chat_cmd.IBattleSessionProvider.arenaVisitor (Runtime property descriptor)
- messenger.proto.bw_chat2.battle_chat_cmd.IBattleSessionProvider — DECLARES_PROPERTY → messenger.proto.bw_chat2.battle_chat_cmd.IBattleSessionProvider.battleCache (Runtime property descriptor)
- messenger.proto.bw_chat2.battle_chat_cmd.IBattleSessionProvider — DECLARES_PROPERTY → messenger.proto.bw_chat2.battle_chat_cmd.IBattleSessionProvider.dynamic (Runtime property descriptor)
- messenger.proto.bw_chat2.battle_chat_cmd.IBattleSessionProvider — DECLARES_PROPERTY → messenger.proto.bw_chat2.battle_chat_cmd.IBattleSessionProvider.invitations (Runtime property descriptor)
- messenger.proto.bw_chat2.battle_chat_cmd.IBattleSessionProvider — DECLARES_PROPERTY → messenger.proto.bw_chat2.battle_chat_cmd.IBattleSessionProvider.isReplayPlaying (Runtime property descriptor)
- messenger.proto.bw_chat2.battle_chat_cmd.IBattleSessionProvider — DECLARES_PROPERTY → messenger.proto.bw_chat2.battle_chat_cmd.IBattleSessionProvider.shared (Runtime property descriptor)
- messenger.proto.bw_chat2.battle_chat_cmd.IBattleSessionProvider — INHERITS → __builtin__.object (Runtime class __bases__)
- messenger.proto.bw_chat2.battle_chat_cmd.OutChatCommand — INHERITS → messenger.proto.entities._ChatCommand (Runtime class __bases__)
- messenger.proto.bw_chat2.battle_chat_cmd.PROTO_TYPE — INHERITS → __builtin__.object (Runtime class __bases__)
- messenger.proto.bw_chat2.battle_chat_cmd.ReceivedBattleChatCommand — DECLARES_METHOD → messenger.proto.bw_chat2.battle_chat_cmd.ReceivedBattleChatCommand._getCommandSenderVehMarker (Runtime class dictionary)
- messenger.proto.bw_chat2.battle_chat_cmd.ReceivedBattleChatCommand — DECLARES_METHOD → messenger.proto.bw_chat2.battle_chat_cmd.ReceivedBattleChatCommand._getCommandVehMarker (Runtime class dictionary)
- messenger.proto.bw_chat2.battle_chat_cmd.ReceivedBattleChatCommand — DECLARES_METHOD → messenger.proto.bw_chat2.battle_chat_cmd.ReceivedBattleChatCommand._getSoundNotification (Runtime class dictionary)
- messenger.proto.bw_chat2.battle_chat_cmd.ReceivedBattleChatCommand — DECLARES_METHOD → messenger.proto.bw_chat2.battle_chat_cmd.ReceivedBattleChatCommand.getCellIndex (Runtime class dictionary)
- messenger.proto.bw_chat2.battle_chat_cmd.ReceivedBattleChatCommand — DECLARES_METHOD → messenger.proto.bw_chat2.battle_chat_cmd.ReceivedBattleChatCommand.getCommandText (Runtime class dictionary)
- messenger.proto.bw_chat2.battle_chat_cmd.ReceivedBattleChatCommand — DECLARES_METHOD → messenger.proto.bw_chat2.battle_chat_cmd.ReceivedBattleChatCommand.getCommandType (Runtime class dictionary)
- messenger.proto.bw_chat2.battle_chat_cmd.ReceivedBattleChatCommand — DECLARES_METHOD → messenger.proto.bw_chat2.battle_chat_cmd.ReceivedBattleChatCommand.getFirstTargetID (Runtime class dictionary)
- messenger.proto.bw_chat2.battle_chat_cmd.ReceivedBattleChatCommand — DECLARES_METHOD → messenger.proto.bw_chat2.battle_chat_cmd.ReceivedBattleChatCommand.getPosition3D (Runtime class dictionary)
- messenger.proto.bw_chat2.battle_chat_cmd.ReceivedBattleChatCommand — DECLARES_METHOD → messenger.proto.bw_chat2.battle_chat_cmd.ReceivedBattleChatCommand.getSecondTargetID (Runtime class dictionary)
- messenger.proto.bw_chat2.battle_chat_cmd.ReceivedBattleChatCommand — DECLARES_METHOD → messenger.proto.bw_chat2.battle_chat_cmd.ReceivedBattleChatCommand.getSenderID (Runtime class dictionary)
- messenger.proto.bw_chat2.battle_chat_cmd.ReceivedBattleChatCommand — DECLARES_METHOD → messenger.proto.bw_chat2.battle_chat_cmd.ReceivedBattleChatCommand.getSenderVehMarker (Runtime class dictionary)
- messenger.proto.bw_chat2.battle_chat_cmd.ReceivedBattleChatCommand — DECLARES_METHOD → messenger.proto.bw_chat2.battle_chat_cmd.ReceivedBattleChatCommand.getSoundEventName (Runtime class dictionary)
- messenger.proto.bw_chat2.battle_chat_cmd.ReceivedBattleChatCommand — DECLARES_METHOD → messenger.proto.bw_chat2.battle_chat_cmd.ReceivedBattleChatCommand.getVehMarker (Runtime class dictionary)
- messenger.proto.bw_chat2.battle_chat_cmd.ReceivedBattleChatCommand — DECLARES_METHOD → messenger.proto.bw_chat2.battle_chat_cmd.ReceivedBattleChatCommand.getVehMarkers (Runtime class dictionary)
- messenger.proto.bw_chat2.battle_chat_cmd.ReceivedBattleChatCommand — DECLARES_METHOD → messenger.proto.bw_chat2.battle_chat_cmd.ReceivedBattleChatCommand.hasTarget (Runtime class dictionary)
- messenger.proto.bw_chat2.battle_chat_cmd.ReceivedBattleChatCommand — DECLARES_METHOD → messenger.proto.bw_chat2.battle_chat_cmd.ReceivedBattleChatCommand.isIgnored (Runtime class dictionary)
- messenger.proto.bw_chat2.battle_chat_cmd.ReceivedBattleChatCommand — DECLARES_METHOD → messenger.proto.bw_chat2.battle_chat_cmd.ReceivedBattleChatCommand.isMsgOnMarker (Runtime class dictionary)
- messenger.proto.bw_chat2.battle_chat_cmd.ReceivedBattleChatCommand — DECLARES_METHOD → messenger.proto.bw_chat2.battle_chat_cmd.ReceivedBattleChatCommand.isOnMinimap (Runtime class dictionary)
- messenger.proto.bw_chat2.battle_chat_cmd.ReceivedBattleChatCommand — DECLARES_METHOD → messenger.proto.bw_chat2.battle_chat_cmd.ReceivedBattleChatCommand.isPrivate (Runtime class dictionary)
- messenger.proto.bw_chat2.battle_chat_cmd.ReceivedBattleChatCommand — DECLARES_METHOD → messenger.proto.bw_chat2.battle_chat_cmd.ReceivedBattleChatCommand.isPublic (Runtime class dictionary)
- messenger.proto.bw_chat2.battle_chat_cmd.ReceivedBattleChatCommand — DECLARES_METHOD → messenger.proto.bw_chat2.battle_chat_cmd.ReceivedBattleChatCommand.isReceiver (Runtime class dictionary)
- messenger.proto.bw_chat2.battle_chat_cmd.ReceivedBattleChatCommand — DECLARES_METHOD → messenger.proto.bw_chat2.battle_chat_cmd.ReceivedBattleChatCommand.isSender (Runtime class dictionary)
- messenger.proto.bw_chat2.battle_chat_cmd.ReceivedBattleChatCommand — DECLARES_METHOD → messenger.proto.bw_chat2.battle_chat_cmd.ReceivedBattleChatCommand.messageOnMarker (Runtime class dictionary)
- messenger.proto.bw_chat2.battle_chat_cmd.ReceivedBattleChatCommand — DECLARES_METHOD → messenger.proto.bw_chat2.battle_chat_cmd.ReceivedBattleChatCommand.showMarkerForReceiver (Runtime class dictionary)
- messenger.proto.bw_chat2.battle_chat_cmd.ReceivedBattleChatCommand — INHERITS → messenger.proto.entities._ChatCommand (Runtime class __bases__)
- messenger.proto.bw_chat2.battle_chat_cmd._ACTIONS — DECLARES_METHOD → messenger.proto.bw_chat2.battle_chat_cmd._ACTIONS.adminChatCommandFromActionID (Runtime class dictionary)
- messenger.proto.bw_chat2.battle_chat_cmd._ACTIONS — DECLARES_METHOD → messenger.proto.bw_chat2.battle_chat_cmd._ACTIONS.battleChatCommandFromActionID (Runtime class dictionary)
- messenger.proto.bw_chat2.battle_chat_cmd._ACTIONS — DECLARES_METHOD → messenger.proto.bw_chat2.battle_chat_cmd._ACTIONS.getActionName (Runtime class dictionary)
- messenger.proto.bw_chat2.battle_chat_cmd._ACTIONS — DECLARES_METHOD → messenger.proto.bw_chat2.battle_chat_cmd._ACTIONS.isBattleChatAction (Runtime class dictionary)
- messenger.proto.bw_chat2.battle_chat_cmd._ACTIONS — DECLARES_METHOD → messenger.proto.bw_chat2.battle_chat_cmd._ACTIONS.isChatActionSusceptibleToBan (Runtime class dictionary)
- messenger.proto.bw_chat2.battle_chat_cmd._ACTIONS — DECLARES_METHOD → messenger.proto.bw_chat2.battle_chat_cmd._ACTIONS.isRateLimitedBroadcastFromClient (Runtime class dictionary)
- messenger.proto.bw_chat2.battle_chat_cmd._ACTIONS — DECLARES_METHOD → messenger.proto.bw_chat2.battle_chat_cmd._ACTIONS.isUnitChatAction (Runtime class dictionary)
- messenger.proto.bw_chat2.battle_chat_cmd._ACTIONS — DECLARES_METHOD → messenger.proto.bw_chat2.battle_chat_cmd._ACTIONS.unitChatCommandFromActionID (Runtime class dictionary)
- messenger.proto.bw_chat2.battle_chat_cmd._OutCmdDecorator — DECLARES_METHOD → messenger.proto.bw_chat2.battle_chat_cmd._OutCmdDecorator.getCommand (Runtime class dictionary)
- messenger.proto.bw_chat2.battle_chat_cmd._OutCmdDecorator — DECLARES_METHOD → messenger.proto.bw_chat2.battle_chat_cmd._OutCmdDecorator.getID (Runtime class dictionary)
- messenger.proto.bw_chat2.battle_chat_cmd._OutCmdDecorator — DECLARES_METHOD → messenger.proto.bw_chat2.battle_chat_cmd._OutCmdDecorator.getProtoType (Runtime class dictionary)
- messenger.proto.bw_chat2.battle_chat_cmd._OutCmdDecorator — DECLARES_METHOD → messenger.proto.bw_chat2.battle_chat_cmd._OutCmdDecorator.getTargetID (Runtime class dictionary)
- messenger.proto.bw_chat2.battle_chat_cmd._OutCmdDecorator — DECLARES_METHOD → messenger.proto.bw_chat2.battle_chat_cmd._OutCmdDecorator.isEnemyTarget (Runtime class dictionary)
- messenger.proto.bw_chat2.battle_chat_cmd._OutCmdDecorator — DECLARES_METHOD → messenger.proto.bw_chat2.battle_chat_cmd._OutCmdDecorator.isServerCommand (Runtime class dictionary)
- messenger.proto.bw_chat2.battle_chat_cmd._OutCmdDecorator — INHERITS → messenger.proto.entities.OutChatCommand (Runtime class __bases__)
- messenger.proto.bw_chat2.battle_chat_cmd._ReceivedCmdDecorator — DECLARES_METHOD → messenger.proto.bw_chat2.battle_chat_cmd._ReceivedCmdDecorator._getCommandSenderVehMarker (Runtime class dictionary)
- messenger.proto.bw_chat2.battle_chat_cmd._ReceivedCmdDecorator — DECLARES_METHOD → messenger.proto.bw_chat2.battle_chat_cmd._ReceivedCmdDecorator._getCommandVehMarker (Runtime class dictionary)
- messenger.proto.bw_chat2.battle_chat_cmd._ReceivedCmdDecorator — DECLARES_METHOD → messenger.proto.bw_chat2.battle_chat_cmd._ReceivedCmdDecorator._getSoundNotification (Runtime class dictionary)
- messenger.proto.bw_chat2.battle_chat_cmd._ReceivedCmdDecorator — DECLARES_METHOD → messenger.proto.bw_chat2.battle_chat_cmd._ReceivedCmdDecorator._getTarget (Runtime class dictionary)
- messenger.proto.bw_chat2.battle_chat_cmd._ReceivedCmdDecorator — DECLARES_METHOD → messenger.proto.bw_chat2.battle_chat_cmd._ReceivedCmdDecorator._handleBaseRelatedCommand (Runtime class dictionary)
- messenger.proto.bw_chat2.battle_chat_cmd._ReceivedCmdDecorator — DECLARES_METHOD → messenger.proto.bw_chat2.battle_chat_cmd._ReceivedCmdDecorator._handleHasTarget (Runtime class dictionary)
- messenger.proto.bw_chat2.battle_chat_cmd._ReceivedCmdDecorator — DECLARES_METHOD → messenger.proto.bw_chat2.battle_chat_cmd._ReceivedCmdDecorator._handleLocationRelatedCommand (Runtime class dictionary)
- messenger.proto.bw_chat2.battle_chat_cmd._ReceivedCmdDecorator — DECLARES_METHOD → messenger.proto.bw_chat2.battle_chat_cmd._ReceivedCmdDecorator._handleOnMinimap (Runtime class dictionary)
- messenger.proto.bw_chat2.battle_chat_cmd._ReceivedCmdDecorator — DECLARES_METHOD → messenger.proto.bw_chat2.battle_chat_cmd._ReceivedCmdDecorator.getCellIndex (Runtime class dictionary)
- messenger.proto.bw_chat2.battle_chat_cmd._ReceivedCmdDecorator — DECLARES_METHOD → messenger.proto.bw_chat2.battle_chat_cmd._ReceivedCmdDecorator.getCommandData (Runtime class dictionary)
- messenger.proto.bw_chat2.battle_chat_cmd._ReceivedCmdDecorator — DECLARES_METHOD → messenger.proto.bw_chat2.battle_chat_cmd._ReceivedCmdDecorator.getCommandText (Runtime class dictionary)
- messenger.proto.bw_chat2.battle_chat_cmd._ReceivedCmdDecorator — DECLARES_METHOD → messenger.proto.bw_chat2.battle_chat_cmd._ReceivedCmdDecorator.getCommendationState (Runtime class dictionary)
- messenger.proto.bw_chat2.battle_chat_cmd._ReceivedCmdDecorator — DECLARES_METHOD → messenger.proto.bw_chat2.battle_chat_cmd._ReceivedCmdDecorator.getFirstTargetID (Runtime class dictionary)
- messenger.proto.bw_chat2.battle_chat_cmd._ReceivedCmdDecorator — DECLARES_METHOD → messenger.proto.bw_chat2.battle_chat_cmd._ReceivedCmdDecorator.getID (Runtime class dictionary)
- messenger.proto.bw_chat2.battle_chat_cmd._ReceivedCmdDecorator — DECLARES_METHOD → messenger.proto.bw_chat2.battle_chat_cmd._ReceivedCmdDecorator.getMarkedBase (Runtime class dictionary)
- messenger.proto.bw_chat2.battle_chat_cmd._ReceivedCmdDecorator — DECLARES_METHOD → messenger.proto.bw_chat2.battle_chat_cmd._ReceivedCmdDecorator.getMarkedObjective (Runtime class dictionary)
- messenger.proto.bw_chat2.battle_chat_cmd._ReceivedCmdDecorator — DECLARES_METHOD → messenger.proto.bw_chat2.battle_chat_cmd._ReceivedCmdDecorator.getMarkedPosition (Runtime class dictionary)
- messenger.proto.bw_chat2.battle_chat_cmd._ReceivedCmdDecorator — DECLARES_METHOD → messenger.proto.bw_chat2.battle_chat_cmd._ReceivedCmdDecorator.getProtoType (Runtime class dictionary)
- messenger.proto.bw_chat2.battle_chat_cmd._ReceivedCmdDecorator — DECLARES_METHOD → messenger.proto.bw_chat2.battle_chat_cmd._ReceivedCmdDecorator.getRepliedToChatCommand (Runtime class dictionary)
- messenger.proto.bw_chat2.battle_chat_cmd._ReceivedCmdDecorator — DECLARES_METHOD → messenger.proto.bw_chat2.battle_chat_cmd._ReceivedCmdDecorator.getSecondTargetID (Runtime class dictionary)
- messenger.proto.bw_chat2.battle_chat_cmd._ReceivedCmdDecorator — DECLARES_METHOD → messenger.proto.bw_chat2.battle_chat_cmd._ReceivedCmdDecorator.getSenderID (Runtime class dictionary)
- messenger.proto.bw_chat2.battle_chat_cmd._ReceivedCmdDecorator — DECLARES_METHOD → messenger.proto.bw_chat2.battle_chat_cmd._ReceivedCmdDecorator.getSenderVehID (Runtime class dictionary)
- messenger.proto.bw_chat2.battle_chat_cmd._ReceivedCmdDecorator — DECLARES_METHOD → messenger.proto.bw_chat2.battle_chat_cmd._ReceivedCmdDecorator.hasNoChatMessage (Runtime class dictionary)
- messenger.proto.bw_chat2.battle_chat_cmd._ReceivedCmdDecorator — DECLARES_METHOD → messenger.proto.bw_chat2.battle_chat_cmd._ReceivedCmdDecorator.hasTarget (Runtime class dictionary)
- messenger.proto.bw_chat2.battle_chat_cmd._ReceivedCmdDecorator — DECLARES_METHOD → messenger.proto.bw_chat2.battle_chat_cmd._ReceivedCmdDecorator.isAutoCommit (Runtime class dictionary)
- messenger.proto.bw_chat2.battle_chat_cmd._ReceivedCmdDecorator — DECLARES_METHOD → messenger.proto.bw_chat2.battle_chat_cmd._ReceivedCmdDecorator.isBaseRelatedCommand (Runtime class dictionary)
- messenger.proto.bw_chat2.battle_chat_cmd._ReceivedCmdDecorator — DECLARES_METHOD → messenger.proto.bw_chat2.battle_chat_cmd._ReceivedCmdDecorator.isCancelReply (Runtime class dictionary)
- messenger.proto.bw_chat2.battle_chat_cmd._ReceivedCmdDecorator — DECLARES_METHOD → messenger.proto.bw_chat2.battle_chat_cmd._ReceivedCmdDecorator.isClearChatCommand (Runtime class dictionary)
- messenger.proto.bw_chat2.battle_chat_cmd._ReceivedCmdDecorator — DECLARES_METHOD → messenger.proto.bw_chat2.battle_chat_cmd._ReceivedCmdDecorator.isEpicGlobalMessage (Runtime class dictionary)
- messenger.proto.bw_chat2.battle_chat_cmd._ReceivedCmdDecorator — DECLARES_METHOD → messenger.proto.bw_chat2.battle_chat_cmd._ReceivedCmdDecorator.isInSilentMode (Runtime class dictionary)
- messenger.proto.bw_chat2.battle_chat_cmd._ReceivedCmdDecorator — DECLARES_METHOD → messenger.proto.bw_chat2.battle_chat_cmd._ReceivedCmdDecorator.isLocationRelatedCommand (Runtime class dictionary)
- messenger.proto.bw_chat2.battle_chat_cmd._ReceivedCmdDecorator — DECLARES_METHOD → messenger.proto.bw_chat2.battle_chat_cmd._ReceivedCmdDecorator.isMarkedObjective (Runtime class dictionary)
- messenger.proto.bw_chat2.battle_chat_cmd._ReceivedCmdDecorator — DECLARES_METHOD → messenger.proto.bw_chat2.battle_chat_cmd._ReceivedCmdDecorator.isMsgOnMarker (Runtime class dictionary)
- messenger.proto.bw_chat2.battle_chat_cmd._ReceivedCmdDecorator — DECLARES_METHOD → messenger.proto.bw_chat2.battle_chat_cmd._ReceivedCmdDecorator.isMuteTypeMessage (Runtime class dictionary)
- messenger.proto.bw_chat2.battle_chat_cmd._ReceivedCmdDecorator — DECLARES_METHOD → messenger.proto.bw_chat2.battle_chat_cmd._ReceivedCmdDecorator.isOnMinimap (Runtime class dictionary)
- messenger.proto.bw_chat2.battle_chat_cmd._ReceivedCmdDecorator — DECLARES_METHOD → messenger.proto.bw_chat2.battle_chat_cmd._ReceivedCmdDecorator.isPrivate (Runtime class dictionary)
- messenger.proto.bw_chat2.battle_chat_cmd._ReceivedCmdDecorator — DECLARES_METHOD → messenger.proto.bw_chat2.battle_chat_cmd._ReceivedCmdDecorator.isPublic (Runtime class dictionary)
- messenger.proto.bw_chat2.battle_chat_cmd._ReceivedCmdDecorator — DECLARES_METHOD → messenger.proto.bw_chat2.battle_chat_cmd._ReceivedCmdDecorator.isReceiver (Runtime class dictionary)
- messenger.proto.bw_chat2.battle_chat_cmd._ReceivedCmdDecorator — DECLARES_METHOD → messenger.proto.bw_chat2.battle_chat_cmd._ReceivedCmdDecorator.isReply (Runtime class dictionary)
- messenger.proto.bw_chat2.battle_chat_cmd._ReceivedCmdDecorator — DECLARES_METHOD → messenger.proto.bw_chat2.battle_chat_cmd._ReceivedCmdDecorator.isSPGAimCommand (Runtime class dictionary)
- messenger.proto.bw_chat2.battle_chat_cmd._ReceivedCmdDecorator — DECLARES_METHOD → messenger.proto.bw_chat2.battle_chat_cmd._ReceivedCmdDecorator.isServerCommand (Runtime class dictionary)
- messenger.proto.bw_chat2.battle_chat_cmd._ReceivedCmdDecorator — DECLARES_METHOD → messenger.proto.bw_chat2.battle_chat_cmd._ReceivedCmdDecorator.isTargetPointCommand (Runtime class dictionary)
- messenger.proto.bw_chat2.battle_chat_cmd._ReceivedCmdDecorator — DECLARES_METHOD → messenger.proto.bw_chat2.battle_chat_cmd._ReceivedCmdDecorator.isTemporarySticky (Runtime class dictionary)
- messenger.proto.bw_chat2.battle_chat_cmd._ReceivedCmdDecorator — DECLARES_METHOD → messenger.proto.bw_chat2.battle_chat_cmd._ReceivedCmdDecorator.isVehicleRelatedCommand (Runtime class dictionary)
- messenger.proto.bw_chat2.battle_chat_cmd._ReceivedCmdDecorator — DECLARES_METHOD → messenger.proto.bw_chat2.battle_chat_cmd._ReceivedCmdDecorator.messageOnMarker (Runtime class dictionary)
- messenger.proto.bw_chat2.battle_chat_cmd._ReceivedCmdDecorator — DECLARES_METHOD → messenger.proto.bw_chat2.battle_chat_cmd._ReceivedCmdDecorator.setSilentMode (Runtime class dictionary)
- messenger.proto.bw_chat2.battle_chat_cmd._ReceivedCmdDecorator — DECLARES_METHOD → messenger.proto.bw_chat2.battle_chat_cmd._ReceivedCmdDecorator.showMarkerForReceiver (Runtime class dictionary)
- messenger.proto.bw_chat2.battle_chat_cmd._ReceivedCmdDecorator — INHERITS → messenger.proto.entities.ReceivedBattleChatCommand (Runtime class __bases__)
- messenger.proto.bw_chat2.battle_chat_cmd.unicode — INHERITS → __builtin__.basestring (Runtime class __bases__)
- messenger.proto.bw_chat2.battle_chat_cmd — EXPOSES_RUNTIME_INSTANCE → messenger_common_chat2.BattleChatCommand (Instance found in module global namespace)
- messenger.proto.bw_chat2.battle_chat_cmd — IMPORTS → Math (Runtime module namespace reference)
- messenger.proto.bw_chat2.battle_chat_cmd — IMPORTS → gui.impl.backport (Runtime module namespace reference)
- messenger.proto.bw_chat2.battle_chat_cmd — IMPORTS → helpers.dependency (Runtime module namespace reference)
- messenger.proto.bw_chat2.battle_chat_cmd — IMPORTS → struct (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:34:23Z | runtime_introspection | Read-only REPL inventory: 175 symbols and 166 relationships.
