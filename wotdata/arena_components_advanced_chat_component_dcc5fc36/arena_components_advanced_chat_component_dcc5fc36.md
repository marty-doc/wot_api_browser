# arena_components.advanced_chat_component runtime API

- Module: arena_components.advanced_chat_component
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T11:47:27Z
- Symbols: 185
- Resources: 0

## Runtime symbols

### arena_components.advanced_chat_component

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 55, 
  "attribute_names": [
    "ARENA_BONUS_TYPE", 
    "AUTOCOMMIT_COMMAND_NAMES", 
    "AdvancedChatCommandData", 
    "AdvancedChatComponent", 
    "BATTLE_CHAT_COMMANDS_BY_NAMES", 
    "BATTLE_CHAT_COMMAND_NAMES", 
    "BattleCommandFactory", 
    "BigWorld", 
    "COMMAND_RESPONDING_MAPPING", 
    "CallbackDelayer", 
    "ChatCommandChange", 
    "ClientArenaComponent", 
    "EMPTY_CHAT_CMD_FLAG", 
    "EMPTY_STATE", 
    "Enum", 
    "IBattleCommunicationsSettings", 
    "IBattleSessionProvider", 
    "LOCATION_CMD_NAMES", 
    "MARKER_ACTION_POSITIVE", 
    "MARKER_ACTION_SUPPORTING_YOU", 
    "MESSENGER_COMMAND_TYPE", 
    "MarkerInFocus", 
    "MarkerType", 
    "MessengerEntry", 
    "ONE_SHOT_COMMANDS_TO_REPLIES", 
    "OrderedDict", 
    "PLAYER_IS_CHAT_CMD_TARGET_FLAG", 
    "ReplyState", 
    "TARGET_CHAT_CMD_FLAG", 
    "USER_ACTION_ID", 
    "VEHICLE_VIEW_STATE", 
    "_ACTIONS", 
    "_CHAT_CMD_CREATE_IF_NO_ORIGINAL_COMMAND_BASES", 
    "_CHAT_CMD_CREATE_IF_NO_ORIGINAL_COMMAND_VEHICLES", 
    "_COMMAND_NAME_TRANSFORM_MARKER_TYPE", 
    "_DEFAULT_ACTIVE_COMMAND_TIME", 
    "_DEFAULT_SPG_AREA_COMMAND_TIME", 
    "_logger", 
    "absolute_import", 
    "avatar_getter", 
    "defaultdict", 
    "dependency", 
    "first", 
    "g_locationPointManager", 
    "g_messengerEvents", 
    "g_mutedMessages", 
    "g_playerEvents", 
    "i18n", 
    "logging", 
    "messageArgs", 
    "namedtuple", 
    "partial", 
    "typing", 
    "viewitems", 
    "viewvalues"
  ]
}

### arena_components.advanced_chat_component.ARENA_BONUS_TYPE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 56, 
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

### arena_components.advanced_chat_component.AdvancedChatCommandData

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

AdvancedChatCommandData(command, commandCreatorVehID, callbackID, owners)

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "callbackID", 
    "command", 
    "commandCreatorVehID", 
    "owners"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

### arena_components.advanced_chat_component.AdvancedChatCommandData._asdict

- Kind: method
- Signature: (t)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "arena_components.advanced_chat_component.AdvancedChatCommandData", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "t"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/BWAutoImport.py", 
    "first_line": 345, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### arena_components.advanced_chat_component.AdvancedChatCommandData._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new AdvancedChatCommandData object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "arena_components.advanced_chat_component.AdvancedChatCommandData", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "cls", 
      "iterable", 
      "new", 
      "len"
    ], 
    "code_flags": 67, 
    "defaults": [
      "<default:__builtin__.builtin_function_or_method>", 
      "<default:__builtin__.builtin_function_or_method>"
    ], 
    "filename": "<string>", 
    "first_line": 12, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### arena_components.advanced_chat_component.AdvancedChatCommandData._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new AdvancedChatCommandData object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "arena_components.advanced_chat_component.AdvancedChatCommandData", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "_self"
    ], 
    "code_flags": 75, 
    "defaults": [], 
    "filename": "<string>", 
    "first_line": 28, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

### arena_components.advanced_chat_component.AdvancedChatCommandData.callbackID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 2

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "arena_components.advanced_chat_component.AdvancedChatCommandData"
}

### arena_components.advanced_chat_component.AdvancedChatCommandData.command

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 0

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "arena_components.advanced_chat_component.AdvancedChatCommandData"
}

### arena_components.advanced_chat_component.AdvancedChatCommandData.commandCreatorVehID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 1

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "arena_components.advanced_chat_component.AdvancedChatCommandData"
}

### arena_components.advanced_chat_component.AdvancedChatCommandData.owners

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 3

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "arena_components.advanced_chat_component.AdvancedChatCommandData"
}

### arena_components.advanced_chat_component.AdvancedChatComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 56, 
  "attribute_names": [
    "_addCommandToList", 
    "_addEpicBattleEventListeners", 
    "_addEventListeners", 
    "_addPositiveMarkerAboveCreator", 
    "_addReplyToCommandList", 
    "_chatCommandsUpdated", 
    "_checkTemporarySticky", 
    "_getActionMarker", 
    "_getCommandCreatorVehID", 
    "_getCorrectReplyCommandName", 
    "_getTargetIDForCommandName", 
    "_getUniqueCallbackID", 
    "_handleBaseCommand", 
    "_handleCancelReply", 
    "_handleClearChatCommands", 
    "_handleMark3DPosition", 
    "_handleObjectiveCommand", 
    "_handleRegularCommand", 
    "_handleReply", 
    "_handleServerLocationCommand", 
    "_handleTargetPointCommand", 
    "_handleVehicleCommand", 
    "_isAliveVehicle", 
    "_isLastPrebattleMarkerOwner", 
    "_isPrebattleWaypoint", 
    "_me_onBattleUserActionReceived", 
    "_notifyReplyCommandUpdate", 
    "_onArenaVehicleKilled", 
    "_onAvatarBecomeNonPlayer", 
    "_onAvatarBecomePlayer", 
    "_onAvatarReady", 
    "_onBattleCommunicationsSettingsChanged", 
    "_onCommandReceived", 
    "_onDestructibleEntityStateChanged", 
    "_onSectorBaseCaptured", 
    "_onServerCommandReceived", 
    "_onVehicleMarkerRemoved", 
    "_onVehicleStateUpdated", 
    "_removeActiveCommands", 
    "_removeActualTargetIfDestroyed", 
    "_removeCommandMarkerCB", 
    "_removeEpicBattleEventsListeners", 
    "_removeEventListenersAndClear", 
    "_removeReplyContributionFromPlayer", 
    "_setFocusedOnMarker", 
    "_setInFocusCB", 
    "_tryRemovalOfPreviousLocationCommands", 
    "_tryRemovingCommandFromMarker", 
    "activate", 
    "battleCommunications", 
    "deactivate", 
    "getCommandDataForTargetIDAndMarkerType", 
    "getReplyStateForTargetIDAndMarkerType", 
    "isTargetAllyCommittedToMe", 
    "removeActualTargetIfDestroyed", 
    "sessionProvider"
  ], 
  "bases": [
    "arena_component_system.client_arena_component_system.ClientArenaComponent"
  ]
}

### arena_components.advanced_chat_component.AdvancedChatComponent._addCommandToList

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "arena_components.advanced_chat_component.AdvancedChatComponent", 
  "signature_details": {
    "arg_count": 7, 
    "argument_names": [
      "self", 
      "commandID", 
      "commandName", 
      "commandCreatorID", 
      "commandTargetID", 
      "command", 
      "activeTime"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "6.0"
    ], 
    "filename": "scripts/client/arena_components/advanced_chat_component.py", 
    "first_line": 622, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### arena_components.advanced_chat_component.AdvancedChatComponent._addEpicBattleEventListeners

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "arena_components.advanced_chat_component.AdvancedChatComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/arena_components/advanced_chat_component.py", 
    "first_line": 245, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### arena_components.advanced_chat_component.AdvancedChatComponent._addEventListeners

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "arena_components.advanced_chat_component.AdvancedChatComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/arena_components/advanced_chat_component.py", 
    "first_line": 224, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### arena_components.advanced_chat_component.AdvancedChatComponent._addPositiveMarkerAboveCreator

- Kind: method
- Signature: (self, vehicleMarkerID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "arena_components.advanced_chat_component.AdvancedChatComponent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicleMarkerID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/arena_components/advanced_chat_component.py", 
    "first_line": 685, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### arena_components.advanced_chat_component.AdvancedChatComponent._addReplyToCommandList

- Kind: method
- Signature: (self, replierVehicleID, targetID, repliedToCommandID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "arena_components.advanced_chat_component.AdvancedChatComponent", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "replierVehicleID", 
      "targetID", 
      "repliedToCommandID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/arena_components/advanced_chat_component.py", 
    "first_line": 883, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### arena_components.advanced_chat_component.AdvancedChatComponent._chatCommandsUpdated

- Kind: method
- Signature: (self, cmdMarkerType, cmdTargetID, cmdID, senderVehID, typeOfUpdate)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "arena_components.advanced_chat_component.AdvancedChatComponent", 
  "signature_details": {
    "arg_count": 6, 
    "argument_names": [
      "self", 
      "cmdMarkerType", 
      "cmdTargetID", 
      "cmdID", 
      "senderVehID", 
      "typeOfUpdate"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client/arena_components/advanced_chat_component.py", 
    "first_line": 362, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### arena_components.advanced_chat_component.AdvancedChatComponent._checkTemporarySticky

- Kind: method
- Signature: (self, commandID, targetID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "arena_components.advanced_chat_component.AdvancedChatComponent", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "commandID", 
      "targetID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/arena_components/advanced_chat_component.py", 
    "first_line": 1133, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### arena_components.advanced_chat_component.AdvancedChatComponent._getActionMarker

- Kind: method
- Signature: (self, cmdID, cmdTargetID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "arena_components.advanced_chat_component.AdvancedChatComponent", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "cmdID", 
      "cmdTargetID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/arena_components/advanced_chat_component.py", 
    "first_line": 444, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### arena_components.advanced_chat_component.AdvancedChatComponent._getCommandCreatorVehID

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "arena_components.advanced_chat_component.AdvancedChatComponent", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "cmd", 
      "allowDeadVehInfo"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/arena_components/advanced_chat_component.py", 
    "first_line": 607, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### arena_components.advanced_chat_component.AdvancedChatComponent._getCorrectReplyCommandName

- Kind: method
- Signature: (self, targetID, replyActionName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "arena_components.advanced_chat_component.AdvancedChatComponent", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "targetID", 
      "replyActionName"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client/arena_components/advanced_chat_component.py", 
    "first_line": 933, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### arena_components.advanced_chat_component.AdvancedChatComponent._getTargetIDForCommandName

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "arena_components.advanced_chat_component.AdvancedChatComponent", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "commandName", 
      "cmd", 
      "allowDeadVehInfo"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/arena_components/advanced_chat_component.py", 
    "first_line": 542, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### arena_components.advanced_chat_component.AdvancedChatComponent._getUniqueCallbackID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "arena_components.advanced_chat_component.AdvancedChatComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/arena_components/advanced_chat_component.py", 
    "first_line": 550, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### arena_components.advanced_chat_component.AdvancedChatComponent._handleBaseCommand

- Kind: method
- Signature: (self, commandName, cmdCreatorID, cmdID, cmdTargetID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "arena_components.advanced_chat_component.AdvancedChatComponent", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "commandName", 
      "cmdCreatorID", 
      "cmdID", 
      "cmdTargetID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/arena_components/advanced_chat_component.py", 
    "first_line": 798, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### arena_components.advanced_chat_component.AdvancedChatComponent._handleCancelReply

- Kind: method
- Signature: (self, cmd)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "arena_components.advanced_chat_component.AdvancedChatComponent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "cmd"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/arena_components/advanced_chat_component.py", 
    "first_line": 1000, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### arena_components.advanced_chat_component.AdvancedChatComponent._handleClearChatCommands

- Kind: method
- Signature: (self, cmd)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "arena_components.advanced_chat_component.AdvancedChatComponent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "cmd"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/arena_components/advanced_chat_component.py", 
    "first_line": 1005, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### arena_components.advanced_chat_component.AdvancedChatComponent._handleMark3DPosition

- Kind: method
- Signature: (self, commandTargetID, creatorVehicleID, commandID, commandName, commandDuration, cmd)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "arena_components.advanced_chat_component.AdvancedChatComponent", 
  "signature_details": {
    "arg_count": 7, 
    "argument_names": [
      "self", 
      "commandTargetID", 
      "creatorVehicleID", 
      "commandID", 
      "commandName", 
      "commandDuration", 
      "cmd"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/arena_components/advanced_chat_component.py", 
    "first_line": 695, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### arena_components.advanced_chat_component.AdvancedChatComponent._handleObjectiveCommand

- Kind: method
- Signature: (self, commandName, cmdCreatorID, cmd)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "arena_components.advanced_chat_component.AdvancedChatComponent", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "commandName", 
      "cmdCreatorID", 
      "cmd"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/arena_components/advanced_chat_component.py", 
    "first_line": 812, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### arena_components.advanced_chat_component.AdvancedChatComponent._handleRegularCommand

- Kind: method
- Signature: (self, cmd)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "arena_components.advanced_chat_component.AdvancedChatComponent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "cmd"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/arena_components/advanced_chat_component.py", 
    "first_line": 826, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### arena_components.advanced_chat_component.AdvancedChatComponent._handleReply

- Kind: method
- Signature: (self, cmd)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "arena_components.advanced_chat_component.AdvancedChatComponent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "cmd"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/arena_components/advanced_chat_component.py", 
    "first_line": 948, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### arena_components.advanced_chat_component.AdvancedChatComponent._handleServerLocationCommand

- Kind: method
- Signature: (self, cmd)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "arena_components.advanced_chat_component.AdvancedChatComponent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "cmd"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/arena_components/advanced_chat_component.py", 
    "first_line": 340, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### arena_components.advanced_chat_component.AdvancedChatComponent._handleTargetPointCommand

- Kind: method
- Signature: (self, targetID, senderID, commandID, cmdName, cmd)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "arena_components.advanced_chat_component.AdvancedChatComponent", 
  "signature_details": {
    "arg_count": 6, 
    "argument_names": [
      "self", 
      "targetID", 
      "senderID", 
      "commandID", 
      "cmdName", 
      "cmd"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/arena_components/advanced_chat_component.py", 
    "first_line": 781, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### arena_components.advanced_chat_component.AdvancedChatComponent._handleVehicleCommand

- Kind: method
- Signature: (self, targetID, senderID, commandID, cmd)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "arena_components.advanced_chat_component.AdvancedChatComponent", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "targetID", 
      "senderID", 
      "commandID", 
      "cmd"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/arena_components/advanced_chat_component.py", 
    "first_line": 714, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### arena_components.advanced_chat_component.AdvancedChatComponent._isAliveVehicle

- Kind: method
- Signature: (self, vehicleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "arena_components.advanced_chat_component.AdvancedChatComponent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicleID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/arena_components/advanced_chat_component.py", 
    "first_line": 503, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### arena_components.advanced_chat_component.AdvancedChatComponent._isLastPrebattleMarkerOwner

- Kind: method
- Signature: (cls, cmdMarkerType, cmdID, commandData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "arena_components.advanced_chat_component.AdvancedChatComponent", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "cls", 
      "cmdMarkerType", 
      "cmdID", 
      "commandData"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/arena_components/advanced_chat_component.py", 
    "first_line": 1231, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### arena_components.advanced_chat_component.AdvancedChatComponent._isPrebattleWaypoint

- Kind: method
- Signature: (cmdMarkerType, cmdID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "arena_components.advanced_chat_component.AdvancedChatComponent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cmdMarkerType", 
      "cmdID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/arena_components/advanced_chat_component.py", 
    "first_line": 1235, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### arena_components.advanced_chat_component.AdvancedChatComponent._me_onBattleUserActionReceived

- Kind: method
- Signature: (self, actionID, user)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "arena_components.advanced_chat_component.AdvancedChatComponent", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "actionID", 
      "user"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/arena_components/advanced_chat_component.py", 
    "first_line": 1099, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### arena_components.advanced_chat_component.AdvancedChatComponent._notifyReplyCommandUpdate

- Kind: method
- Signature: (self, targetID, replierVehicleID, commandID, oldReplyCount, newReplycount)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "arena_components.advanced_chat_component.AdvancedChatComponent", 
  "signature_details": {
    "arg_count": 6, 
    "argument_names": [
      "self", 
      "targetID", 
      "replierVehicleID", 
      "commandID", 
      "oldReplyCount", 
      "newReplycount"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/arena_components/advanced_chat_component.py", 
    "first_line": 1086, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### arena_components.advanced_chat_component.AdvancedChatComponent._onArenaVehicleKilled

- Kind: method
- Signature: (self, targetID, attackerID, equipmentID, reason, numVehiclesAffected)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "arena_components.advanced_chat_component.AdvancedChatComponent", 
  "signature_details": {
    "arg_count": 6, 
    "argument_names": [
      "self", 
      "targetID", 
      "attackerID", 
      "equipmentID", 
      "reason", 
      "numVehiclesAffected"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/arena_components/advanced_chat_component.py", 
    "first_line": 476, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### arena_components.advanced_chat_component.AdvancedChatComponent._onAvatarBecomeNonPlayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "arena_components.advanced_chat_component.AdvancedChatComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/arena_components/advanced_chat_component.py", 
    "first_line": 522, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### arena_components.advanced_chat_component.AdvancedChatComponent._onAvatarBecomePlayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "arena_components.advanced_chat_component.AdvancedChatComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/arena_components/advanced_chat_component.py", 
    "first_line": 511, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### arena_components.advanced_chat_component.AdvancedChatComponent._onAvatarReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "arena_components.advanced_chat_component.AdvancedChatComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/arena_components/advanced_chat_component.py", 
    "first_line": 144, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### arena_components.advanced_chat_component.AdvancedChatComponent._onBattleCommunicationsSettingsChanged

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "arena_components.advanced_chat_component.AdvancedChatComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/arena_components/advanced_chat_component.py", 
    "first_line": 1118, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### arena_components.advanced_chat_component.AdvancedChatComponent._onCommandReceived

- Kind: method
- Signature: (self, cmd)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "arena_components.advanced_chat_component.AdvancedChatComponent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "cmd"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/arena_components/advanced_chat_component.py", 
    "first_line": 577, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### arena_components.advanced_chat_component.AdvancedChatComponent._onDestructibleEntityStateChanged

- Kind: method
- Signature: (self, entityID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "arena_components.advanced_chat_component.AdvancedChatComponent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "entityID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/arena_components/advanced_chat_component.py", 
    "first_line": 447, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### arena_components.advanced_chat_component.AdvancedChatComponent._onSectorBaseCaptured

- Kind: method
- Signature: (self, baseId, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "arena_components.advanced_chat_component.AdvancedChatComponent", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "baseId", 
      "_"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/arena_components/advanced_chat_component.py", 
    "first_line": 468, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### arena_components.advanced_chat_component.AdvancedChatComponent._onServerCommandReceived

- Kind: method
- Signature: (self, cmd)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "arena_components.advanced_chat_component.AdvancedChatComponent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "cmd"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/arena_components/advanced_chat_component.py", 
    "first_line": 305, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### arena_components.advanced_chat_component.AdvancedChatComponent._onVehicleMarkerRemoved

- Kind: method
- Signature: (self, vehicleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "arena_components.advanced_chat_component.AdvancedChatComponent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicleID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/arena_components/advanced_chat_component.py", 
    "first_line": 533, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### arena_components.advanced_chat_component.AdvancedChatComponent._onVehicleStateUpdated

- Kind: method
- Signature: (self, state, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "arena_components.advanced_chat_component.AdvancedChatComponent", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "state", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/arena_components/advanced_chat_component.py", 
    "first_line": 301, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### arena_components.advanced_chat_component.AdvancedChatComponent._removeActiveCommands

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "arena_components.advanced_chat_component.AdvancedChatComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/arena_components/advanced_chat_component.py", 
    "first_line": 554, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### arena_components.advanced_chat_component.AdvancedChatComponent._removeActualTargetIfDestroyed

- Kind: method
- Signature: (self, commands, playerVehID, targetID, markerType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "arena_components.advanced_chat_component.AdvancedChatComponent", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "commands", 
      "playerVehID", 
      "targetID", 
      "markerType"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/arena_components/advanced_chat_component.py", 
    "first_line": 492, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### arena_components.advanced_chat_component.AdvancedChatComponent._removeCommandMarkerCB

- Kind: method
- Signature: (self, removeCommandID, removeCommandTargetID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "arena_components.advanced_chat_component.AdvancedChatComponent", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "removeCommandID", 
      "removeCommandTargetID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/arena_components/advanced_chat_component.py", 
    "first_line": 1216, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### arena_components.advanced_chat_component.AdvancedChatComponent._removeEpicBattleEventsListeners

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "arena_components.advanced_chat_component.AdvancedChatComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/arena_components/advanced_chat_component.py", 
    "first_line": 287, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### arena_components.advanced_chat_component.AdvancedChatComponent._removeEventListenersAndClear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "arena_components.advanced_chat_component.AdvancedChatComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/arena_components/advanced_chat_component.py", 
    "first_line": 259, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### arena_components.advanced_chat_component.AdvancedChatComponent._removeReplyContributionFromPlayer

- Kind: method
- Signature: (self, replierVehID, newTargetType, newTargetID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "arena_components.advanced_chat_component.AdvancedChatComponent", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "replierVehID", 
      "newTargetType", 
      "newTargetID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/arena_components/advanced_chat_component.py", 
    "first_line": 1042, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### arena_components.advanced_chat_component.AdvancedChatComponent._setFocusedOnMarker

- Kind: method
- Signature: (self, targetID, markerType, repliedToCommandID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "arena_components.advanced_chat_component.AdvancedChatComponent", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "targetID", 
      "markerType", 
      "repliedToCommandID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/arena_components/advanced_chat_component.py", 
    "first_line": 912, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### arena_components.advanced_chat_component.AdvancedChatComponent._setInFocusCB

- Kind: method
- Signature: (self, commandID, commandTargetID, markerType, isOneShot, isTemporary)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "arena_components.advanced_chat_component.AdvancedChatComponent", 
  "signature_details": {
    "arg_count": 6, 
    "argument_names": [
      "self", 
      "commandID", 
      "commandTargetID", 
      "markerType", 
      "isOneShot", 
      "isTemporary"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/arena_components/advanced_chat_component.py", 
    "first_line": 1207, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### arena_components.advanced_chat_component.AdvancedChatComponent._tryRemovalOfPreviousLocationCommands

- Kind: method
- Signature: (self, ucmdCreatorID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "arena_components.advanced_chat_component.AdvancedChatComponent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "ucmdCreatorID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/arena_components/advanced_chat_component.py", 
    "first_line": 1155, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### arena_components.advanced_chat_component.AdvancedChatComponent._tryRemovingCommandFromMarker

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "arena_components.advanced_chat_component.AdvancedChatComponent", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "commandID", 
      "targetID", 
      "forceRemove"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/arena_components/advanced_chat_component.py", 
    "first_line": 1171, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### arena_components.advanced_chat_component.AdvancedChatComponent.activate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "arena_components.advanced_chat_component.AdvancedChatComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/arena_components/advanced_chat_component.py", 
    "first_line": 103, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### arena_components.advanced_chat_component.AdvancedChatComponent.deactivate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "arena_components.advanced_chat_component.AdvancedChatComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/arena_components/advanced_chat_component.py", 
    "first_line": 131, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### arena_components.advanced_chat_component.AdvancedChatComponent.getCommandDataForTargetIDAndMarkerType

- Kind: method
- Signature: (self, targetID, targetMarkerType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "arena_components.advanced_chat_component.AdvancedChatComponent", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "targetID", 
      "targetMarkerType"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/arena_components/advanced_chat_component.py", 
    "first_line": 190, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### arena_components.advanced_chat_component.AdvancedChatComponent.getReplyStateForTargetIDAndMarkerType

- Kind: method
- Signature: (self, targetID, targetMarkerType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "arena_components.advanced_chat_component.AdvancedChatComponent", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "targetID", 
      "targetMarkerType"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client/arena_components/advanced_chat_component.py", 
    "first_line": 150, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### arena_components.advanced_chat_component.AdvancedChatComponent.isTargetAllyCommittedToMe

- Kind: method
- Signature: (self, targetID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "arena_components.advanced_chat_component.AdvancedChatComponent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "targetID"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client/arena_components/advanced_chat_component.py", 
    "first_line": 202, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### arena_components.advanced_chat_component.AdvancedChatComponent.removeActualTargetIfDestroyed

- Kind: method
- Signature: (self, targetID, markerType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "arena_components.advanced_chat_component.AdvancedChatComponent", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "targetID", 
      "markerType"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/arena_components/advanced_chat_component.py", 
    "first_line": 219, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### arena_components.advanced_chat_component.BATTLE_CHAT_COMMAND_NAMES

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 63, 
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

### arena_components.advanced_chat_component.BattleCommandFactory

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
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

### arena_components.advanced_chat_component.BattleCommandFactory.create4Reload

- Kind: method
- Signature: (self, isCassetteClip, timeLeft, quantity)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "arena_components.advanced_chat_component.BattleCommandFactory", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "isCassetteClip", 
      "timeLeft", 
      "quantity"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/bw_chat2/battle_chat_cmd.py", 
    "first_line": 603, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### arena_components.advanced_chat_component.BattleCommandFactory.createByAction

- Kind: method
- Signature: (actionID, args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "arena_components.advanced_chat_component.BattleCommandFactory", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "actionID", 
      "args"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/bw_chat2/battle_chat_cmd.py", 
    "first_line": 535, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### arena_components.advanced_chat_component.BattleCommandFactory.createByBaseIndexAndName

- Kind: method
- Signature: (self, pointID, commandName, baseName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "arena_components.advanced_chat_component.BattleCommandFactory", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "pointID", 
      "commandName", 
      "baseName"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/bw_chat2/battle_chat_cmd.py", 
    "first_line": 593, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### arena_components.advanced_chat_component.BattleCommandFactory.createByGlobalMsgName

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "arena_components.advanced_chat_component.BattleCommandFactory", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "actionID", 
      "baseName"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/messenger/proto/bw_chat2/battle_chat_cmd.py", 
    "first_line": 551, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### arena_components.advanced_chat_component.BattleCommandFactory.createByName

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "arena_components.advanced_chat_component.BattleCommandFactory", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "name", 
      "args"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/messenger/proto/bw_chat2/battle_chat_cmd.py", 
    "first_line": 543, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### arena_components.advanced_chat_component.BattleCommandFactory.createByNameTarget

- Kind: method
- Signature: (self, name, targetID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "arena_components.advanced_chat_component.BattleCommandFactory", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "name", 
      "targetID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/bw_chat2/battle_chat_cmd.py", 
    "first_line": 561, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### arena_components.advanced_chat_component.BattleCommandFactory.createByObjectiveIndex

- Kind: method
- Signature: (self, idx, isAtk, actionName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "arena_components.advanced_chat_component.BattleCommandFactory", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "idx", 
      "isAtk", 
      "actionName"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/bw_chat2/battle_chat_cmd.py", 
    "first_line": 583, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### arena_components.advanced_chat_component.BattleCommandFactory.createByPosition

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "arena_components.advanced_chat_component.BattleCommandFactory", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "position", 
      "name", 
      "reloadTime"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "0.0"
    ], 
    "filename": "scripts/client/messenger/proto/bw_chat2/battle_chat_cmd.py", 
    "first_line": 571, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### arena_components.advanced_chat_component.BattleCommandFactory.createCancelReplyByName

- Kind: method
- Signature: (self, replyID, replyType, replierID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "arena_components.advanced_chat_component.BattleCommandFactory", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "replyID", 
      "replyType", 
      "replierID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/bw_chat2/battle_chat_cmd.py", 
    "first_line": 636, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### arena_components.advanced_chat_component.BattleCommandFactory.createClearChatCommandsFromTarget

- Kind: method
- Signature: (self, targetID, targetMarkerType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "arena_components.advanced_chat_component.BattleCommandFactory", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "targetID", 
      "targetMarkerType"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/bw_chat2/battle_chat_cmd.py", 
    "first_line": 640, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### arena_components.advanced_chat_component.BattleCommandFactory.createReplyByName

- Kind: method
- Signature: (self, replyID, replyType, replierID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "arena_components.advanced_chat_component.BattleCommandFactory", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "replyID", 
      "replyType", 
      "replierID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/bw_chat2/battle_chat_cmd.py", 
    "first_line": 632, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### arena_components.advanced_chat_component.BattleCommandFactory.createSPGAimTargetCommand

- Kind: method
- Signature: (self, targetID, reloadTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "arena_components.advanced_chat_component.BattleCommandFactory", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "targetID", 
      "reloadTime"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/bw_chat2/battle_chat_cmd.py", 
    "first_line": 539, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### arena_components.advanced_chat_component.BattleCommandFactory.getEnemyTargetCommandsIDs

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "arena_components.advanced_chat_component.BattleCommandFactory", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/bw_chat2/battle_chat_cmd.py", 
    "first_line": 644, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### arena_components.advanced_chat_component.ChatCommandChange

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "CHAT_CMD_TRIGGERED", 
    "CHAT_CMD_WAS_REMOVED", 
    "CHAT_CMD_WAS_REPLIED", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### arena_components.advanced_chat_component.ClientArenaComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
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

### arena_components.advanced_chat_component.ClientArenaComponent.addSyncDataCallback

- Kind: method
- Signature: (self, syncDataObjectType, key, handler)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "arena_components.advanced_chat_component.ClientArenaComponent", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "syncDataObjectType", 
      "key", 
      "handler"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/arena_component_system/client_arena_component_system.py", 
    "first_line": 55, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### arena_components.advanced_chat_component.ClientArenaComponent.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "arena_components.advanced_chat_component.ClientArenaComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/arena_component_system/client_arena_component_system.py", 
    "first_line": 36, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### arena_components.advanced_chat_component.ClientArenaComponent.getSyncDataObjectData

- Kind: method
- Signature: (self, syncDataObjectType, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "arena_components.advanced_chat_component.ClientArenaComponent", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "syncDataObjectType", 
      "key"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/arena_component_system/client_arena_component_system.py", 
    "first_line": 74, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### arena_components.advanced_chat_component.ClientArenaComponent.removeSyncDataCallback

- Kind: method
- Signature: (self, syncDataObjectType, key, handler)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "arena_components.advanced_chat_component.ClientArenaComponent", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "syncDataObjectType", 
      "key", 
      "handler"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/arena_component_system/client_arena_component_system.py", 
    "first_line": 65, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### arena_components.advanced_chat_component.ClientArenaComponent.update

- Kind: method
- Signature: (self, updateType, argStr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "arena_components.advanced_chat_component.ClientArenaComponent", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "updateType", 
      "argStr"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/arena_component_system/client_arena_component_system.py", 
    "first_line": 45, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### arena_components.advanced_chat_component.EMPTY_CHAT_CMD_FLAG

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### arena_components.advanced_chat_component.EMPTY_STATE

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### arena_components.advanced_chat_component.Enum

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Generic enumeration.

    Derive from this class to define new enumerations.



Attributes JSON:
{
  "attribute_count": 7, 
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

### arena_components.advanced_chat_component.Enum._convert

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "arena_components.advanced_chat_component.Enum", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "cls", 
      "name", 
      "module", 
      "filter", 
      "source"
    ], 
    "code_flags": 3, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/common/site-packages/enum34-1.1.10/enum/__init__.py", 
    "first_line": 789, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### arena_components.advanced_chat_component.IBattleCommunicationsSettings

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "fini", 
    "init", 
    "isEnabled", 
    "onChanged", 
    "showBaseMarkers", 
    "showCalloutMessages", 
    "showCommendationsFeedbackOnReceive", 
    "showInPlayerList", 
    "showLocationMarkers", 
    "showStickyMarkers"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### arena_components.advanced_chat_component.IBattleCommunicationsSettings.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "arena_components.advanced_chat_component.IBattleCommunicationsSettings", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/account_helpers/settings_core.py", 
    "first_line": 177, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### arena_components.advanced_chat_component.IBattleCommunicationsSettings.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "arena_components.advanced_chat_component.IBattleCommunicationsSettings", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/account_helpers/settings_core.py", 
    "first_line": 174, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### arena_components.advanced_chat_component.IBattleCommunicationsSettings.isEnabled

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "arena_components.advanced_chat_component.IBattleCommunicationsSettings"
}

### arena_components.advanced_chat_component.IBattleCommunicationsSettings.showBaseMarkers

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "arena_components.advanced_chat_component.IBattleCommunicationsSettings"
}

### arena_components.advanced_chat_component.IBattleCommunicationsSettings.showCalloutMessages

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "arena_components.advanced_chat_component.IBattleCommunicationsSettings"
}

### arena_components.advanced_chat_component.IBattleCommunicationsSettings.showCommendationsFeedbackOnReceive

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "arena_components.advanced_chat_component.IBattleCommunicationsSettings"
}

### arena_components.advanced_chat_component.IBattleCommunicationsSettings.showInPlayerList

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "arena_components.advanced_chat_component.IBattleCommunicationsSettings"
}

### arena_components.advanced_chat_component.IBattleCommunicationsSettings.showLocationMarkers

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "arena_components.advanced_chat_component.IBattleCommunicationsSettings"
}

### arena_components.advanced_chat_component.IBattleCommunicationsSettings.showStickyMarkers

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "arena_components.advanced_chat_component.IBattleCommunicationsSettings"
}

### arena_components.advanced_chat_component.IBattleSessionProvider

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 38, 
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

### arena_components.advanced_chat_component.IBattleSessionProvider.addArenaCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "arena_components.advanced_chat_component.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "controller"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1018, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### arena_components.advanced_chat_component.IBattleSessionProvider.addHitDirection

- Kind: method
- Signature: (self, hitDirYaw, attackerID, damage, isBlocked, critFlags, isHighExplosive, damagedID, attackReasonID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "arena_components.advanced_chat_component.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 9, 
    "argument_names": [
      "self", 
      "hitDirYaw", 
      "attackerID", 
      "damage", 
      "isBlocked", 
      "critFlags", 
      "isHighExplosive", 
      "damagedID", 
      "attackReasonID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1087, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### arena_components.advanced_chat_component.IBattleSessionProvider.addViewComponent

- Kind: method
- Signature: (self, componentID, component, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "arena_components.advanced_chat_component.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "componentID", 
      "component"
    ], 
    "code_flags": 16459, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1034, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

### arena_components.advanced_chat_component.IBattleSessionProvider.arenaVisitor

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "arena_components.advanced_chat_component.IBattleSessionProvider"
}

### arena_components.advanced_chat_component.IBattleSessionProvider.battleCache

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "arena_components.advanced_chat_component.IBattleSessionProvider"
}

### arena_components.advanced_chat_component.IBattleSessionProvider.dynamic

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "arena_components.advanced_chat_component.IBattleSessionProvider"
}

### arena_components.advanced_chat_component.IBattleSessionProvider.exit

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "arena_components.advanced_chat_component.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1046, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### arena_components.advanced_chat_component.IBattleSessionProvider.getArenaDP

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "arena_components.advanced_chat_component.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1014, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### arena_components.advanced_chat_component.IBattleSessionProvider.getCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "arena_components.advanced_chat_component.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 998, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### arena_components.advanced_chat_component.IBattleSessionProvider.getExitResult

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "arena_components.advanced_chat_component.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1042, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### arena_components.advanced_chat_component.IBattleSessionProvider.handleContexChatCommand

- Kind: method
- Signature: (self, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "arena_components.advanced_chat_component.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "key"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1104, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### arena_components.advanced_chat_component.IBattleSessionProvider.handleShortcutChatCommand

- Kind: method
- Signature: (self, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "arena_components.advanced_chat_component.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "key"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1100, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### arena_components.advanced_chat_component.IBattleSessionProvider.invalidateVehicleState

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "arena_components.advanced_chat_component.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "state", 
      "value", 
      "vehicleID"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "0"
    ], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1071, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### arena_components.advanced_chat_component.IBattleSessionProvider.invitations

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "arena_components.advanced_chat_component.IBattleSessionProvider"
}

### arena_components.advanced_chat_component.IBattleSessionProvider.isReplayPlaying

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "arena_components.advanced_chat_component.IBattleSessionProvider"
}

### arena_components.advanced_chat_component.IBattleSessionProvider.movingToRespawnBase

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "arena_components.advanced_chat_component.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicle"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1067, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### arena_components.advanced_chat_component.IBattleSessionProvider.registerViewComponents

- Kind: method
- Signature: (self, *data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "arena_components.advanced_chat_component.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1030, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### arena_components.advanced_chat_component.IBattleSessionProvider.registerViewComponentsCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "arena_components.advanced_chat_component.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "controller"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1026, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### arena_components.advanced_chat_component.IBattleSessionProvider.removeArenaCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "arena_components.advanced_chat_component.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "controller"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1022, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### arena_components.advanced_chat_component.IBattleSessionProvider.removeViewComponent

- Kind: method
- Signature: (self, componentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "arena_components.advanced_chat_component.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "componentID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1038, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### arena_components.advanced_chat_component.IBattleSessionProvider.repairPointAction

- Kind: method
- Signature: (self, repairPointIndex, action, nextActionTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "arena_components.advanced_chat_component.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "repairPointIndex", 
      "action", 
      "nextActionTime"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1079, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### arena_components.advanced_chat_component.IBattleSessionProvider.sendRequest

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "arena_components.advanced_chat_component.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "ctx", 
      "callback", 
      "allowDelay"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1002, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### arena_components.advanced_chat_component.IBattleSessionProvider.setPlayerVehicle

- Kind: method
- Signature: (self, vID, vDesc)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "arena_components.advanced_chat_component.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "vID", 
      "vDesc"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1006, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### arena_components.advanced_chat_component.IBattleSessionProvider.setVehicleHealth

- Kind: method
- Signature: (self, isPlayerVehicle, vehicleID, newHealth, attackerID, attackReasonID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "arena_components.advanced_chat_component.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 6, 
    "argument_names": [
      "self", 
      "isPlayerVehicle", 
      "vehicleID", 
      "newHealth", 
      "attackerID", 
      "attackReasonID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1075, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### arena_components.advanced_chat_component.IBattleSessionProvider.shared

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "arena_components.advanced_chat_component.IBattleSessionProvider"
}

### arena_components.advanced_chat_component.IBattleSessionProvider.start

- Kind: method
- Signature: (self, setup)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "arena_components.advanced_chat_component.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "setup"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1051, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### arena_components.advanced_chat_component.IBattleSessionProvider.startVehicleVisual

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "arena_components.advanced_chat_component.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "vProxy", 
      "isImmediate"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1092, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### arena_components.advanced_chat_component.IBattleSessionProvider.stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "arena_components.advanced_chat_component.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1055, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### arena_components.advanced_chat_component.IBattleSessionProvider.stopVehicleVisual

- Kind: method
- Signature: (self, vehicleID, isPlayerVehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "arena_components.advanced_chat_component.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "vehicleID", 
      "isPlayerVehicle"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1096, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### arena_components.advanced_chat_component.IBattleSessionProvider.switchToPostmortem

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "arena_components.advanced_chat_component.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "noRespawnPossible", 
      "respawnAvailable"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "True", 
      "False"
    ], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1059, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### arena_components.advanced_chat_component.IBattleSessionProvider.switchVehicle

- Kind: method
- Signature: (self, vehicleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "arena_components.advanced_chat_component.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicleID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1010, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### arena_components.advanced_chat_component.IBattleSessionProvider.updateAvatarPrivateStats

- Kind: method
- Signature: (self, stats)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "arena_components.advanced_chat_component.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "stats"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1083, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### arena_components.advanced_chat_component.IBattleSessionProvider.updateObservedVehicleData

- Kind: method
- Signature: (self, vID, extraData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "arena_components.advanced_chat_component.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "vID", 
      "extraData"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1112, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### arena_components.advanced_chat_component.IBattleSessionProvider.updateVehicleEffects

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "arena_components.advanced_chat_component.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicle"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1108, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### arena_components.advanced_chat_component.IBattleSessionProvider.updateVehicleQuickShellChanger

- Kind: method
- Signature: (self, isActive)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "arena_components.advanced_chat_component.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "isActive"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1063, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### arena_components.advanced_chat_component.MARKER_ACTION_POSITIVE

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### arena_components.advanced_chat_component.MARKER_ACTION_SUPPORTING_YOU

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### arena_components.advanced_chat_component.MESSENGER_COMMAND_TYPE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "ADMIN", 
    "BATTLE", 
    "UNDEFINED"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### arena_components.advanced_chat_component.MarkerInFocus

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "isFocused"
  ], 
  "bases": [
    "arena_components.advanced_chat_component.MarkerInFocus"
  ]
}

### arena_components.advanced_chat_component.MarkerInFocus.isFocused

- Kind: method
- Signature: (self, targetID, markerType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "arena_components.advanced_chat_component.MarkerInFocus", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "targetID", 
      "markerType"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/arena_components/advanced_chat_component.py", 
    "first_line": 84, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### arena_components.advanced_chat_component.MarkerType

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
  "attribute_names": [
    "BASE_MARKER_TYPE", 
    "HEADQUARTER_MARKER_TYPE", 
    "INVALID_MARKER_TYPE", 
    "LOCATION_MARKER_TYPE", 
    "NON_INTERACTIVE", 
    "TARGET_POINT_MARKER_TYPE", 
    "VEHICLE_MARKER_TYPE", 
    "ZONE_MARKER_TYPE", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_", 
    "getEnumValueByName"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### arena_components.advanced_chat_component.MarkerType.getEnumValueByName

- Kind: method
- Signature: (markerTypeName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "arena_components.advanced_chat_component.MarkerType", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "markerTypeName"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/chat_commands_consts.py", 
    "first_line": 192, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### arena_components.advanced_chat_component.OrderedDict

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 18, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "clear", 
    "copy", 
    "fromkeys", 
    "items", 
    "iteritems", 
    "iterkeys", 
    "itervalues", 
    "keys", 
    "move_to_end", 
    "pop", 
    "popitem", 
    "setdefault", 
    "update", 
    "values"
  ], 
  "bases": [
    "__builtin__.dict", 
    "_abcoll.MutableMapping"
  ]
}

### arena_components.advanced_chat_component.OrderedDict.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "arena_components.advanced_chat_component.OrderedDict", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16467, 
    "defaults": [], 
    "filename": "scripts/common/BWAutoImport.py", 
    "first_line": 248, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### arena_components.advanced_chat_component.OrderedDict.copy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "arena_components.advanced_chat_component.OrderedDict", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16467, 
    "defaults": [], 
    "filename": "scripts/common/BWAutoImport.py", 
    "first_line": 318, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### arena_components.advanced_chat_component.OrderedDict.fromkeys

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "arena_components.advanced_chat_component.OrderedDict", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "iterable", 
      "value"
    ], 
    "code_flags": 16467, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/common/BWAutoImport.py", 
    "first_line": 322, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### arena_components.advanced_chat_component.OrderedDict.items

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "arena_components.advanced_chat_component.OrderedDict", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/_abcoll.py", 
    "first_line": 412, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### arena_components.advanced_chat_component.OrderedDict.iteritems

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "arena_components.advanced_chat_component.OrderedDict", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16499, 
    "defaults": [], 
    "filename": "scripts/common/BWAutoImport.py", 
    "first_line": 220, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### arena_components.advanced_chat_component.OrderedDict.iterkeys

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "arena_components.advanced_chat_component.OrderedDict", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16499, 
    "defaults": [], 
    "filename": "scripts/common/BWAutoImport.py", 
    "first_line": 211, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### arena_components.advanced_chat_component.OrderedDict.itervalues

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "arena_components.advanced_chat_component.OrderedDict", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16499, 
    "defaults": [], 
    "filename": "scripts/common/BWAutoImport.py", 
    "first_line": 224, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### arena_components.advanced_chat_component.OrderedDict.keys

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "arena_components.advanced_chat_component.OrderedDict", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/_abcoll.py", 
    "first_line": 408, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### arena_components.advanced_chat_component.OrderedDict.move_to_end

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "arena_components.advanced_chat_component.OrderedDict", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "key", 
      "last"
    ], 
    "code_flags": 16467, 
    "defaults": [
      "True"
    ], 
    "filename": "scripts/common/BWAutoImport.py", 
    "first_line": 278, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### arena_components.advanced_chat_component.OrderedDict.pop

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "arena_components.advanced_chat_component.OrderedDict", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "key", 
      "default"
    ], 
    "code_flags": 67, 
    "defaults": [
      "<default:__builtin__.object>"
    ], 
    "filename": "scripts/common/Lib/_abcoll.py", 
    "first_line": 514, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### arena_components.advanced_chat_component.OrderedDict.popitem

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "arena_components.advanced_chat_component.OrderedDict", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "last"
    ], 
    "code_flags": 16467, 
    "defaults": [
      "True"
    ], 
    "filename": "scripts/common/BWAutoImport.py", 
    "first_line": 255, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### arena_components.advanced_chat_component.OrderedDict.setdefault

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "arena_components.advanced_chat_component.OrderedDict", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "key", 
      "default"
    ], 
    "code_flags": 67, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/common/Lib/_abcoll.py", 
    "first_line": 576, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### arena_components.advanced_chat_component.OrderedDict.update

- Kind: method
- Signature: (*args, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "arena_components.advanced_chat_component.OrderedDict", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 79, 
    "defaults": [], 
    "filename": "scripts/common/Lib/_abcoll.py", 
    "first_line": 548, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### arena_components.advanced_chat_component.OrderedDict.values

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "arena_components.advanced_chat_component.OrderedDict", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/_abcoll.py", 
    "first_line": 416, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### arena_components.advanced_chat_component.PLAYER_IS_CHAT_CMD_TARGET_FLAG

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### arena_components.advanced_chat_component.ReplyState

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "CAN_CANCEL_REPLY", 
    "CAN_CONFIRM", 
    "CAN_REPLY", 
    "CAN_RESPOND", 
    "NO_REPLY", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### arena_components.advanced_chat_component.TARGET_CHAT_CMD_FLAG

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### arena_components.advanced_chat_component.USER_ACTION_ID

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "FRIEND_ADDED", 
    "FRIEND_REMOVED", 
    "GROUPS_CHANGED", 
    "IGNORED_ADDED", 
    "IGNORED_REMOVED", 
    "MUTE_SET", 
    "MUTE_UNSET", 
    "NOTE_CHANGED", 
    "SUBSCRIPTION_CHANGED", 
    "TMP_IGNORED_ADDED", 
    "TMP_IGNORED_REMOVED", 
    "UNDEFINED"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### arena_components.advanced_chat_component.VEHICLE_VIEW_STATE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 79, 
  "attribute_names": [
    "ADAPTATION_HEALTH_RESTORE", 
    "AGGRESSIVE_DETECTION", 
    "ALLY_SUPPORT", 
    "AOE_HEAL", 
    "AOE_INSPIRE", 
    "AOE_ZONE", 
    "AUTO_ROTATION", 
    "BERSERK", 
    "BERSERKER", 
    "BLIZZARD_ZONE", 
    "BURNOUT", 
    "BURNOUT_UNAVAILABLE_DUE_TO_BROKEN_ENGINE", 
    "BURNOUT_WARNING", 
    "CAPTURE_BLOCKED", 
    "CLIENT_ONLY", 
    "CONCENTRATION", 
    "CORRODING_SHOT", 
    "CREW_DEACTIVATED", 
    "CRUISE_MODE", 
    "DANGER_ZONE", 
    "DEATHZONE", 
    "DEATHZONE_TIMER", 
    "DEATH_INFO", 
    "DEBUFF", 
    "DESTROYED", 
    "DESTROY_TIMER", 
    "DEVICES", 
    "DOT_EFFECT", 
    "DUAL_GUN_CHARGER", 
    "DUAL_GUN_MODE", 
    "DUAL_GUN_STATE_UPDATED", 
    "FAST_RECHARGE", 
    "FIRE", 
    "FIRE_CIRCLE", 
    "FIRE_ZONE", 
    "FOG_ZONE", 
    "GUN_RELOAD_BOOST", 
    "HEALING", 
    "HEALTH", 
    "HUNTER", 
    "ILLUMINATION_FLARE_SPOTTED", 
    "INSPIRE", 
    "JUGGERNAUT", 
    "LOOT", 
    "LS_BUFF", 
    "LS_MAX_HEALTH", 
    "MAP_DEATH_ZONE", 
    "MARCH", 
    "PERSONAL_DEATHZONE", 
    "PLAYER_INFO", 
    "POINT_OF_INTEREST_STATE", 
    "POINT_OF_INTEREST_VEHICLE_STATE", 
    "PROGRESS_CIRCLE", 
    "RAIN_ZONE", 
    "RECOVERY", 
    "REPAIRING", 
    "REPAIR_POINT", 
    "RESPAWNING", 
    "RISKY_ATTACK_BUFF", 
    "RISKY_ATTACK_HEAL", 
    "SANDSTORM_ZONE", 
    "SCC_DISABLE_SHOT", 
    "SHOT_PASSION", 
    "SIEGE_MODE", 
    "SMOKE", 
    "SMOKE_ZONE", 
    "SNIPER", 
    "SPEED", 
    "STEALTH_RADAR", 
    "STUN", 
    "SURE_SHOT", 
    "SWITCHING", 
    "TARGET_DESIGNATOR", 
    "THUNDER_STRIKE", 
    "TORNADO_ZONE", 
    "UNDER_FIRE", 
    "VEHICLE_CHANGED", 
    "WARNING_ZONE", 
    "WEATHER_ZONES"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### arena_components.advanced_chat_component._ACTIONS

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 32, 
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

### arena_components.advanced_chat_component._ACTIONS.adminChatCommandFromActionID

- Kind: method
- Signature: (actionID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "arena_components.advanced_chat_component._ACTIONS", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "actionID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/messenger_common_chat2.py", 
    "first_line": 432, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### arena_components.advanced_chat_component._ACTIONS.battleChatCommandFromActionID

- Kind: method
- Signature: (actionID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "arena_components.advanced_chat_component._ACTIONS", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "actionID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/messenger_common_chat2.py", 
    "first_line": 414, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### arena_components.advanced_chat_component._ACTIONS.getActionName

- Kind: method
- Signature: (actionID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "arena_components.advanced_chat_component._ACTIONS", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "actionID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/messenger_common_chat2.py", 
    "first_line": 340, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### arena_components.advanced_chat_component._ACTIONS.isBattleChatAction

- Kind: method
- Signature: (actionID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "arena_components.advanced_chat_component._ACTIONS", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "actionID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/messenger_common_chat2.py", 
    "first_line": 364, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### arena_components.advanced_chat_component._ACTIONS.isChatActionSusceptibleToBan

- Kind: method
- Signature: (actionID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "arena_components.advanced_chat_component._ACTIONS", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "actionID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/messenger_common_chat2.py", 
    "first_line": 401, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### arena_components.advanced_chat_component._ACTIONS.isRateLimitedBroadcastFromClient

- Kind: method
- Signature: (actionID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "arena_components.advanced_chat_component._ACTIONS", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "actionID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/messenger_common_chat2.py", 
    "first_line": 379, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### arena_components.advanced_chat_component._ACTIONS.isUnitChatAction

- Kind: method
- Signature: (actionID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "arena_components.advanced_chat_component._ACTIONS", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "actionID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/messenger_common_chat2.py", 
    "first_line": 371, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### arena_components.advanced_chat_component._ACTIONS.unitChatCommandFromActionID

- Kind: method
- Signature: (actionID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "arena_components.advanced_chat_component._ACTIONS", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "actionID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/messenger_common_chat2.py", 
    "first_line": 423, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### arena_components.advanced_chat_component._DEFAULT_ACTIVE_COMMAND_TIME

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.float"
}

### arena_components.advanced_chat_component._DEFAULT_SPG_AREA_COMMAND_TIME

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.float"
}

### arena_components.advanced_chat_component._logger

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

### arena_components.advanced_chat_component.defaultdict

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

defaultdict(default_factory[, ...]) --> dict with default factory

The default factory is called without arguments to produce
a new value when a key is not present, in __getitem__ only.
A defaultdict compares equal to a dict with the same items.
All remaining arguments are treated the same as if they were
passed to the dict constructor, including keyword arguments.


Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "copy", 
    "default_factory"
  ], 
  "bases": [
    "__builtin__.dict"
  ]
}

### arena_components.advanced_chat_component.first

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "sequence", 
      "default"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client_common/shared_utils/__init__.py", 
    "first_line": 109, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### arena_components.advanced_chat_component.g_locationPointManager

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    {
      "name": "_LocationPointManager__activeLocationMarkerID", 
      "type": "__builtin__.NoneType"
    }, 
    {
      "name": "_LocationPointManager__markedAreas", 
      "type": "__builtin__.dict"
    }, 
    {
      "name": "_CallbackDelayer__callbacks", 
      "type": "__builtin__.dict"
    }, 
    {
      "name": "_LocationPointManager__visualisationData", 
      "type": "__builtin__.dict"
    }, 
    {
      "name": "_LocationPointManager__resources", 
      "type": "__builtin__.dict"
    }
  ], 
  "class": "battleground.location_point_manager.LocationPointManager"
}

### arena_components.advanced_chat_component.g_playerEvents

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 83, 
  "attribute_names": [
    {
      "name": "onPlayerEntityChangeCanceled", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAccountGlobalRatingChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onServerStatsReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onVehicleLockChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onEmptyBattleHintsQueue", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleJoined", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleRosterReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onDisconnected", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onObservedByEnemy", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAccountComponentsSynced", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleLeft", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAccountBecomePlayer", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onHideBattleHint", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onArenaJoinFailure", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onInventoryResync", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onNotification", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onKickedFromArena", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onCollectPrebattleInvites", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleJoinFailure", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAvatarObserverVehicleChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleInvitationAccepted", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onKickedFromUnitsQueue", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onLoadingMilestoneReached", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAvatarReady", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAvatarBecomeNonPlayer", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onVehicleBecomeElite", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAccountShowGUI", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onShowBattleHint", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleInvitationsError", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onTracerReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onOffersResync", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onUILoggingStarted", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onEnqueued", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleInvitesStatus", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPlatformBlueprintsConvertSaleLimits", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onEventNotificationsChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAvatarVehicleLeaveWorld", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onGuiCacheSyncCompleted", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onKickWhileLoginReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onShopResyncStarted", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "crosshairPanelInitialized", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onStatsResync", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onSightPointerEnemySpotted", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onTeamChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onKickedFromPrebattle", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onLoginQueueNumberReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPlayerEntityChanging", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattlesListReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onEnqueueFailure", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onIGRTypeChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAccountBecomeNonPlayer", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onArenaPeriodChange", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onRenewableSubscriptionStatusChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleInvitesChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onRoundFinished", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onVehicleEntityCreated", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onDossiersResync", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrbDispatcherCreated", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "isPlayerEntityChanging", 
      "type": "__builtin__.bool"
    }, 
    {
      "name": "onClientUpdated", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onCenterIsLongDisconnected", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onQueueInfoReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onDequeued", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onArenaListReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onEventsDataChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onConfigModelUpdated", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onArenaCreated", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPMLocksChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleAutoInvitesChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onWeeklyQuestsInfoChange", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onClanMembersListChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onDailyQuestsInfoChange", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onBattleResultsReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onServerReplayEntering", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onShopResync", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onShowDevelopmentInfo", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onUpdateSpecBattlesWindow", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onServerReplayExiting", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAvatarBecomePlayer", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onKickedFromQueue", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onClientSynchronize", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPeripheryRoutingGroupReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleInvitationsChanged", 
      "type": "Event.SafeEvent"
    }
  ], 
  "class": "PlayerEvents._PlayerEvents"
}

### arena_components.advanced_chat_component.messageArgs

- Kind: function
- Signature: (int32Arg1=0, int64Arg1=0, floatArg1=0, strArg1=, strArg2=, int8Arg1=0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 6, 
    "argument_names": [
      "int32Arg1", 
      "int64Arg1", 
      "floatArg1", 
      "strArg1", 
      "strArg2", 
      "int8Arg1"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "0", 
      "0", 
      "0", 
      "", 
      "", 
      "0"
    ], 
    "filename": "scripts/common/messenger_common_chat2.py", 
    "first_line": 60, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### arena_components.advanced_chat_component.namedtuple

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/common/BWAutoImport.py", 
    "first_line": 353, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### arena_components.advanced_chat_component.partial

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

partial(func, *args, **keywords) - new function with partial application
    of the given arguments and keywords.


Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "args", 
    "func", 
    "keywords"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### arena_components.advanced_chat_component.viewitems

- Kind: function
- Signature: (obj, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "obj"
    ], 
    "code_flags": 75, 
    "defaults": [], 
    "filename": "scripts/common/site-packages/future-1.0.0/future/utils/__init__.py", 
    "first_line": 272, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

### arena_components.advanced_chat_component.viewvalues

- Kind: function
- Signature: (obj, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "obj"
    ], 
    "code_flags": 75, 
    "defaults": [], 
    "filename": "scripts/common/site-packages/future-1.0.0/future/utils/__init__.py", 
    "first_line": 296, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- arena_components.advanced_chat_component.AdvancedChatCommandData — DECLARES_METHOD → arena_components.advanced_chat_component.AdvancedChatCommandData._asdict (Runtime class dictionary)
- arena_components.advanced_chat_component.AdvancedChatCommandData — DECLARES_METHOD → arena_components.advanced_chat_component.AdvancedChatCommandData._make (Runtime class dictionary)
- arena_components.advanced_chat_component.AdvancedChatCommandData — DECLARES_METHOD → arena_components.advanced_chat_component.AdvancedChatCommandData._replace (Runtime class dictionary)
- arena_components.advanced_chat_component.AdvancedChatCommandData — DECLARES_PROPERTY → arena_components.advanced_chat_component.AdvancedChatCommandData.callbackID (Runtime property descriptor)
- arena_components.advanced_chat_component.AdvancedChatCommandData — DECLARES_PROPERTY → arena_components.advanced_chat_component.AdvancedChatCommandData.command (Runtime property descriptor)
- arena_components.advanced_chat_component.AdvancedChatCommandData — DECLARES_PROPERTY → arena_components.advanced_chat_component.AdvancedChatCommandData.commandCreatorVehID (Runtime property descriptor)
- arena_components.advanced_chat_component.AdvancedChatCommandData — DECLARES_PROPERTY → arena_components.advanced_chat_component.AdvancedChatCommandData.owners (Runtime property descriptor)
- arena_components.advanced_chat_component.AdvancedChatCommandData — INHERITS → __builtin__.tuple (Runtime class __bases__)
- arena_components.advanced_chat_component.AdvancedChatComponent — DECLARES_METHOD → arena_components.advanced_chat_component.AdvancedChatComponent._addCommandToList (Runtime class dictionary)
- arena_components.advanced_chat_component.AdvancedChatComponent — DECLARES_METHOD → arena_components.advanced_chat_component.AdvancedChatComponent._addEpicBattleEventListeners (Runtime class dictionary)
- arena_components.advanced_chat_component.AdvancedChatComponent — DECLARES_METHOD → arena_components.advanced_chat_component.AdvancedChatComponent._addEventListeners (Runtime class dictionary)
- arena_components.advanced_chat_component.AdvancedChatComponent — DECLARES_METHOD → arena_components.advanced_chat_component.AdvancedChatComponent._addPositiveMarkerAboveCreator (Runtime class dictionary)
- arena_components.advanced_chat_component.AdvancedChatComponent — DECLARES_METHOD → arena_components.advanced_chat_component.AdvancedChatComponent._addReplyToCommandList (Runtime class dictionary)
- arena_components.advanced_chat_component.AdvancedChatComponent — DECLARES_METHOD → arena_components.advanced_chat_component.AdvancedChatComponent._chatCommandsUpdated (Runtime class dictionary)
- arena_components.advanced_chat_component.AdvancedChatComponent — DECLARES_METHOD → arena_components.advanced_chat_component.AdvancedChatComponent._checkTemporarySticky (Runtime class dictionary)
- arena_components.advanced_chat_component.AdvancedChatComponent — DECLARES_METHOD → arena_components.advanced_chat_component.AdvancedChatComponent._getActionMarker (Runtime class dictionary)
- arena_components.advanced_chat_component.AdvancedChatComponent — DECLARES_METHOD → arena_components.advanced_chat_component.AdvancedChatComponent._getCommandCreatorVehID (Runtime class dictionary)
- arena_components.advanced_chat_component.AdvancedChatComponent — DECLARES_METHOD → arena_components.advanced_chat_component.AdvancedChatComponent._getCorrectReplyCommandName (Runtime class dictionary)
- arena_components.advanced_chat_component.AdvancedChatComponent — DECLARES_METHOD → arena_components.advanced_chat_component.AdvancedChatComponent._getTargetIDForCommandName (Runtime class dictionary)
- arena_components.advanced_chat_component.AdvancedChatComponent — DECLARES_METHOD → arena_components.advanced_chat_component.AdvancedChatComponent._getUniqueCallbackID (Runtime class dictionary)
- arena_components.advanced_chat_component.AdvancedChatComponent — DECLARES_METHOD → arena_components.advanced_chat_component.AdvancedChatComponent._handleBaseCommand (Runtime class dictionary)
- arena_components.advanced_chat_component.AdvancedChatComponent — DECLARES_METHOD → arena_components.advanced_chat_component.AdvancedChatComponent._handleCancelReply (Runtime class dictionary)
- arena_components.advanced_chat_component.AdvancedChatComponent — DECLARES_METHOD → arena_components.advanced_chat_component.AdvancedChatComponent._handleClearChatCommands (Runtime class dictionary)
- arena_components.advanced_chat_component.AdvancedChatComponent — DECLARES_METHOD → arena_components.advanced_chat_component.AdvancedChatComponent._handleMark3DPosition (Runtime class dictionary)
- arena_components.advanced_chat_component.AdvancedChatComponent — DECLARES_METHOD → arena_components.advanced_chat_component.AdvancedChatComponent._handleObjectiveCommand (Runtime class dictionary)
- arena_components.advanced_chat_component.AdvancedChatComponent — DECLARES_METHOD → arena_components.advanced_chat_component.AdvancedChatComponent._handleRegularCommand (Runtime class dictionary)
- arena_components.advanced_chat_component.AdvancedChatComponent — DECLARES_METHOD → arena_components.advanced_chat_component.AdvancedChatComponent._handleReply (Runtime class dictionary)
- arena_components.advanced_chat_component.AdvancedChatComponent — DECLARES_METHOD → arena_components.advanced_chat_component.AdvancedChatComponent._handleServerLocationCommand (Runtime class dictionary)
- arena_components.advanced_chat_component.AdvancedChatComponent — DECLARES_METHOD → arena_components.advanced_chat_component.AdvancedChatComponent._handleTargetPointCommand (Runtime class dictionary)
- arena_components.advanced_chat_component.AdvancedChatComponent — DECLARES_METHOD → arena_components.advanced_chat_component.AdvancedChatComponent._handleVehicleCommand (Runtime class dictionary)
- arena_components.advanced_chat_component.AdvancedChatComponent — DECLARES_METHOD → arena_components.advanced_chat_component.AdvancedChatComponent._isAliveVehicle (Runtime class dictionary)
- arena_components.advanced_chat_component.AdvancedChatComponent — DECLARES_METHOD → arena_components.advanced_chat_component.AdvancedChatComponent._isLastPrebattleMarkerOwner (Runtime class dictionary)
- arena_components.advanced_chat_component.AdvancedChatComponent — DECLARES_METHOD → arena_components.advanced_chat_component.AdvancedChatComponent._isPrebattleWaypoint (Runtime class dictionary)
- arena_components.advanced_chat_component.AdvancedChatComponent — DECLARES_METHOD → arena_components.advanced_chat_component.AdvancedChatComponent._me_onBattleUserActionReceived (Runtime class dictionary)
- arena_components.advanced_chat_component.AdvancedChatComponent — DECLARES_METHOD → arena_components.advanced_chat_component.AdvancedChatComponent._notifyReplyCommandUpdate (Runtime class dictionary)
- arena_components.advanced_chat_component.AdvancedChatComponent — DECLARES_METHOD → arena_components.advanced_chat_component.AdvancedChatComponent._onArenaVehicleKilled (Runtime class dictionary)
- arena_components.advanced_chat_component.AdvancedChatComponent — DECLARES_METHOD → arena_components.advanced_chat_component.AdvancedChatComponent._onAvatarBecomeNonPlayer (Runtime class dictionary)
- arena_components.advanced_chat_component.AdvancedChatComponent — DECLARES_METHOD → arena_components.advanced_chat_component.AdvancedChatComponent._onAvatarBecomePlayer (Runtime class dictionary)
- arena_components.advanced_chat_component.AdvancedChatComponent — DECLARES_METHOD → arena_components.advanced_chat_component.AdvancedChatComponent._onAvatarReady (Runtime class dictionary)
- arena_components.advanced_chat_component.AdvancedChatComponent — DECLARES_METHOD → arena_components.advanced_chat_component.AdvancedChatComponent._onBattleCommunicationsSettingsChanged (Runtime class dictionary)
- arena_components.advanced_chat_component.AdvancedChatComponent — DECLARES_METHOD → arena_components.advanced_chat_component.AdvancedChatComponent._onCommandReceived (Runtime class dictionary)
- arena_components.advanced_chat_component.AdvancedChatComponent — DECLARES_METHOD → arena_components.advanced_chat_component.AdvancedChatComponent._onDestructibleEntityStateChanged (Runtime class dictionary)
- arena_components.advanced_chat_component.AdvancedChatComponent — DECLARES_METHOD → arena_components.advanced_chat_component.AdvancedChatComponent._onSectorBaseCaptured (Runtime class dictionary)
- arena_components.advanced_chat_component.AdvancedChatComponent — DECLARES_METHOD → arena_components.advanced_chat_component.AdvancedChatComponent._onServerCommandReceived (Runtime class dictionary)
- arena_components.advanced_chat_component.AdvancedChatComponent — DECLARES_METHOD → arena_components.advanced_chat_component.AdvancedChatComponent._onVehicleMarkerRemoved (Runtime class dictionary)
- arena_components.advanced_chat_component.AdvancedChatComponent — DECLARES_METHOD → arena_components.advanced_chat_component.AdvancedChatComponent._onVehicleStateUpdated (Runtime class dictionary)
- arena_components.advanced_chat_component.AdvancedChatComponent — DECLARES_METHOD → arena_components.advanced_chat_component.AdvancedChatComponent._removeActiveCommands (Runtime class dictionary)
- arena_components.advanced_chat_component.AdvancedChatComponent — DECLARES_METHOD → arena_components.advanced_chat_component.AdvancedChatComponent._removeActualTargetIfDestroyed (Runtime class dictionary)
- arena_components.advanced_chat_component.AdvancedChatComponent — DECLARES_METHOD → arena_components.advanced_chat_component.AdvancedChatComponent._removeCommandMarkerCB (Runtime class dictionary)
- arena_components.advanced_chat_component.AdvancedChatComponent — DECLARES_METHOD → arena_components.advanced_chat_component.AdvancedChatComponent._removeEpicBattleEventsListeners (Runtime class dictionary)
- arena_components.advanced_chat_component.AdvancedChatComponent — DECLARES_METHOD → arena_components.advanced_chat_component.AdvancedChatComponent._removeEventListenersAndClear (Runtime class dictionary)
- arena_components.advanced_chat_component.AdvancedChatComponent — DECLARES_METHOD → arena_components.advanced_chat_component.AdvancedChatComponent._removeReplyContributionFromPlayer (Runtime class dictionary)
- arena_components.advanced_chat_component.AdvancedChatComponent — DECLARES_METHOD → arena_components.advanced_chat_component.AdvancedChatComponent._setFocusedOnMarker (Runtime class dictionary)
- arena_components.advanced_chat_component.AdvancedChatComponent — DECLARES_METHOD → arena_components.advanced_chat_component.AdvancedChatComponent._setInFocusCB (Runtime class dictionary)
- arena_components.advanced_chat_component.AdvancedChatComponent — DECLARES_METHOD → arena_components.advanced_chat_component.AdvancedChatComponent._tryRemovalOfPreviousLocationCommands (Runtime class dictionary)
- arena_components.advanced_chat_component.AdvancedChatComponent — DECLARES_METHOD → arena_components.advanced_chat_component.AdvancedChatComponent._tryRemovingCommandFromMarker (Runtime class dictionary)
- arena_components.advanced_chat_component.AdvancedChatComponent — DECLARES_METHOD → arena_components.advanced_chat_component.AdvancedChatComponent.activate (Runtime class dictionary)
- arena_components.advanced_chat_component.AdvancedChatComponent — DECLARES_METHOD → arena_components.advanced_chat_component.AdvancedChatComponent.deactivate (Runtime class dictionary)
- arena_components.advanced_chat_component.AdvancedChatComponent — DECLARES_METHOD → arena_components.advanced_chat_component.AdvancedChatComponent.getCommandDataForTargetIDAndMarkerType (Runtime class dictionary)
- arena_components.advanced_chat_component.AdvancedChatComponent — DECLARES_METHOD → arena_components.advanced_chat_component.AdvancedChatComponent.getReplyStateForTargetIDAndMarkerType (Runtime class dictionary)
- arena_components.advanced_chat_component.AdvancedChatComponent — DECLARES_METHOD → arena_components.advanced_chat_component.AdvancedChatComponent.isTargetAllyCommittedToMe (Runtime class dictionary)
- arena_components.advanced_chat_component.AdvancedChatComponent — DECLARES_METHOD → arena_components.advanced_chat_component.AdvancedChatComponent.removeActualTargetIfDestroyed (Runtime class dictionary)
- arena_components.advanced_chat_component.AdvancedChatComponent — INHERITS → arena_component_system.client_arena_component_system.ClientArenaComponent (Runtime class __bases__)
- arena_components.advanced_chat_component.BATTLE_CHAT_COMMAND_NAMES — INHERITS → __builtin__.object (Runtime class __bases__)
- arena_components.advanced_chat_component.BattleCommandFactory — DECLARES_METHOD → arena_components.advanced_chat_component.BattleCommandFactory.create4Reload (Runtime class dictionary)
- arena_components.advanced_chat_component.BattleCommandFactory — DECLARES_METHOD → arena_components.advanced_chat_component.BattleCommandFactory.createByAction (Runtime class dictionary)
- arena_components.advanced_chat_component.BattleCommandFactory — DECLARES_METHOD → arena_components.advanced_chat_component.BattleCommandFactory.createByBaseIndexAndName (Runtime class dictionary)
- arena_components.advanced_chat_component.BattleCommandFactory — DECLARES_METHOD → arena_components.advanced_chat_component.BattleCommandFactory.createByGlobalMsgName (Runtime class dictionary)
- arena_components.advanced_chat_component.BattleCommandFactory — DECLARES_METHOD → arena_components.advanced_chat_component.BattleCommandFactory.createByName (Runtime class dictionary)
- arena_components.advanced_chat_component.BattleCommandFactory — DECLARES_METHOD → arena_components.advanced_chat_component.BattleCommandFactory.createByNameTarget (Runtime class dictionary)
- arena_components.advanced_chat_component.BattleCommandFactory — DECLARES_METHOD → arena_components.advanced_chat_component.BattleCommandFactory.createByObjectiveIndex (Runtime class dictionary)
- arena_components.advanced_chat_component.BattleCommandFactory — DECLARES_METHOD → arena_components.advanced_chat_component.BattleCommandFactory.createByPosition (Runtime class dictionary)
- arena_components.advanced_chat_component.BattleCommandFactory — DECLARES_METHOD → arena_components.advanced_chat_component.BattleCommandFactory.createCancelReplyByName (Runtime class dictionary)
- arena_components.advanced_chat_component.BattleCommandFactory — DECLARES_METHOD → arena_components.advanced_chat_component.BattleCommandFactory.createClearChatCommandsFromTarget (Runtime class dictionary)
- arena_components.advanced_chat_component.BattleCommandFactory — DECLARES_METHOD → arena_components.advanced_chat_component.BattleCommandFactory.createReplyByName (Runtime class dictionary)
- arena_components.advanced_chat_component.BattleCommandFactory — DECLARES_METHOD → arena_components.advanced_chat_component.BattleCommandFactory.createSPGAimTargetCommand (Runtime class dictionary)
- arena_components.advanced_chat_component.BattleCommandFactory — DECLARES_METHOD → arena_components.advanced_chat_component.BattleCommandFactory.getEnemyTargetCommandsIDs (Runtime class dictionary)
- arena_components.advanced_chat_component.BattleCommandFactory — INHERITS → messenger.proto.interfaces.IBattleCommandFactory (Runtime class __bases__)
- arena_components.advanced_chat_component.ChatCommandChange — INHERITS → enum.Enum (Runtime class __bases__)
- arena_components.advanced_chat_component.ClientArenaComponent — DECLARES_METHOD → arena_components.advanced_chat_component.ClientArenaComponent.addSyncDataCallback (Runtime class dictionary)
- arena_components.advanced_chat_component.ClientArenaComponent — DECLARES_METHOD → arena_components.advanced_chat_component.ClientArenaComponent.destroy (Runtime class dictionary)
- arena_components.advanced_chat_component.ClientArenaComponent — DECLARES_METHOD → arena_components.advanced_chat_component.ClientArenaComponent.getSyncDataObjectData (Runtime class dictionary)
- arena_components.advanced_chat_component.ClientArenaComponent — DECLARES_METHOD → arena_components.advanced_chat_component.ClientArenaComponent.removeSyncDataCallback (Runtime class dictionary)
- arena_components.advanced_chat_component.ClientArenaComponent — DECLARES_METHOD → arena_components.advanced_chat_component.ClientArenaComponent.update (Runtime class dictionary)
- arena_components.advanced_chat_component.ClientArenaComponent — INHERITS → components_base.component.Component (Runtime class __bases__)
- arena_components.advanced_chat_component.Enum — DECLARES_METHOD → arena_components.advanced_chat_component.Enum._convert (Runtime class dictionary)
- arena_components.advanced_chat_component.Enum — INHERITS → __builtin__.object (Runtime class __bases__)
- arena_components.advanced_chat_component.IBattleCommunicationsSettings — DECLARES_METHOD → arena_components.advanced_chat_component.IBattleCommunicationsSettings.fini (Runtime class dictionary)
- arena_components.advanced_chat_component.IBattleCommunicationsSettings — DECLARES_METHOD → arena_components.advanced_chat_component.IBattleCommunicationsSettings.init (Runtime class dictionary)
- arena_components.advanced_chat_component.IBattleCommunicationsSettings — DECLARES_PROPERTY → arena_components.advanced_chat_component.IBattleCommunicationsSettings.isEnabled (Runtime property descriptor)
- arena_components.advanced_chat_component.IBattleCommunicationsSettings — DECLARES_PROPERTY → arena_components.advanced_chat_component.IBattleCommunicationsSettings.showBaseMarkers (Runtime property descriptor)
- arena_components.advanced_chat_component.IBattleCommunicationsSettings — DECLARES_PROPERTY → arena_components.advanced_chat_component.IBattleCommunicationsSettings.showCalloutMessages (Runtime property descriptor)
- arena_components.advanced_chat_component.IBattleCommunicationsSettings — DECLARES_PROPERTY → arena_components.advanced_chat_component.IBattleCommunicationsSettings.showCommendationsFeedbackOnReceive (Runtime property descriptor)
- arena_components.advanced_chat_component.IBattleCommunicationsSettings — DECLARES_PROPERTY → arena_components.advanced_chat_component.IBattleCommunicationsSettings.showInPlayerList (Runtime property descriptor)
- arena_components.advanced_chat_component.IBattleCommunicationsSettings — DECLARES_PROPERTY → arena_components.advanced_chat_component.IBattleCommunicationsSettings.showLocationMarkers (Runtime property descriptor)
- arena_components.advanced_chat_component.IBattleCommunicationsSettings — DECLARES_PROPERTY → arena_components.advanced_chat_component.IBattleCommunicationsSettings.showStickyMarkers (Runtime property descriptor)
- arena_components.advanced_chat_component.IBattleCommunicationsSettings — INHERITS → __builtin__.object (Runtime class __bases__)
- arena_components.advanced_chat_component.IBattleSessionProvider — DECLARES_METHOD → arena_components.advanced_chat_component.IBattleSessionProvider.addArenaCtrl (Runtime class dictionary)
- arena_components.advanced_chat_component.IBattleSessionProvider — DECLARES_METHOD → arena_components.advanced_chat_component.IBattleSessionProvider.addHitDirection (Runtime class dictionary)
- arena_components.advanced_chat_component.IBattleSessionProvider — DECLARES_METHOD → arena_components.advanced_chat_component.IBattleSessionProvider.addViewComponent (Runtime class dictionary)
- arena_components.advanced_chat_component.IBattleSessionProvider — DECLARES_METHOD → arena_components.advanced_chat_component.IBattleSessionProvider.exit (Runtime class dictionary)
- arena_components.advanced_chat_component.IBattleSessionProvider — DECLARES_METHOD → arena_components.advanced_chat_component.IBattleSessionProvider.getArenaDP (Runtime class dictionary)
- arena_components.advanced_chat_component.IBattleSessionProvider — DECLARES_METHOD → arena_components.advanced_chat_component.IBattleSessionProvider.getCtx (Runtime class dictionary)
- arena_components.advanced_chat_component.IBattleSessionProvider — DECLARES_METHOD → arena_components.advanced_chat_component.IBattleSessionProvider.getExitResult (Runtime class dictionary)
- arena_components.advanced_chat_component.IBattleSessionProvider — DECLARES_METHOD → arena_components.advanced_chat_component.IBattleSessionProvider.handleContexChatCommand (Runtime class dictionary)
- arena_components.advanced_chat_component.IBattleSessionProvider — DECLARES_METHOD → arena_components.advanced_chat_component.IBattleSessionProvider.handleShortcutChatCommand (Runtime class dictionary)
- arena_components.advanced_chat_component.IBattleSessionProvider — DECLARES_METHOD → arena_components.advanced_chat_component.IBattleSessionProvider.invalidateVehicleState (Runtime class dictionary)
- arena_components.advanced_chat_component.IBattleSessionProvider — DECLARES_METHOD → arena_components.advanced_chat_component.IBattleSessionProvider.movingToRespawnBase (Runtime class dictionary)
- arena_components.advanced_chat_component.IBattleSessionProvider — DECLARES_METHOD → arena_components.advanced_chat_component.IBattleSessionProvider.registerViewComponents (Runtime class dictionary)
- arena_components.advanced_chat_component.IBattleSessionProvider — DECLARES_METHOD → arena_components.advanced_chat_component.IBattleSessionProvider.registerViewComponentsCtrl (Runtime class dictionary)
- arena_components.advanced_chat_component.IBattleSessionProvider — DECLARES_METHOD → arena_components.advanced_chat_component.IBattleSessionProvider.removeArenaCtrl (Runtime class dictionary)
- arena_components.advanced_chat_component.IBattleSessionProvider — DECLARES_METHOD → arena_components.advanced_chat_component.IBattleSessionProvider.removeViewComponent (Runtime class dictionary)
- arena_components.advanced_chat_component.IBattleSessionProvider — DECLARES_METHOD → arena_components.advanced_chat_component.IBattleSessionProvider.repairPointAction (Runtime class dictionary)
- arena_components.advanced_chat_component.IBattleSessionProvider — DECLARES_METHOD → arena_components.advanced_chat_component.IBattleSessionProvider.sendRequest (Runtime class dictionary)
- arena_components.advanced_chat_component.IBattleSessionProvider — DECLARES_METHOD → arena_components.advanced_chat_component.IBattleSessionProvider.setPlayerVehicle (Runtime class dictionary)
- arena_components.advanced_chat_component.IBattleSessionProvider — DECLARES_METHOD → arena_components.advanced_chat_component.IBattleSessionProvider.setVehicleHealth (Runtime class dictionary)
- arena_components.advanced_chat_component.IBattleSessionProvider — DECLARES_METHOD → arena_components.advanced_chat_component.IBattleSessionProvider.start (Runtime class dictionary)
- arena_components.advanced_chat_component.IBattleSessionProvider — DECLARES_METHOD → arena_components.advanced_chat_component.IBattleSessionProvider.startVehicleVisual (Runtime class dictionary)
- arena_components.advanced_chat_component.IBattleSessionProvider — DECLARES_METHOD → arena_components.advanced_chat_component.IBattleSessionProvider.stop (Runtime class dictionary)
- arena_components.advanced_chat_component.IBattleSessionProvider — DECLARES_METHOD → arena_components.advanced_chat_component.IBattleSessionProvider.stopVehicleVisual (Runtime class dictionary)
- arena_components.advanced_chat_component.IBattleSessionProvider — DECLARES_METHOD → arena_components.advanced_chat_component.IBattleSessionProvider.switchToPostmortem (Runtime class dictionary)
- arena_components.advanced_chat_component.IBattleSessionProvider — DECLARES_METHOD → arena_components.advanced_chat_component.IBattleSessionProvider.switchVehicle (Runtime class dictionary)
- arena_components.advanced_chat_component.IBattleSessionProvider — DECLARES_METHOD → arena_components.advanced_chat_component.IBattleSessionProvider.updateAvatarPrivateStats (Runtime class dictionary)
- arena_components.advanced_chat_component.IBattleSessionProvider — DECLARES_METHOD → arena_components.advanced_chat_component.IBattleSessionProvider.updateObservedVehicleData (Runtime class dictionary)
- arena_components.advanced_chat_component.IBattleSessionProvider — DECLARES_METHOD → arena_components.advanced_chat_component.IBattleSessionProvider.updateVehicleEffects (Runtime class dictionary)
- arena_components.advanced_chat_component.IBattleSessionProvider — DECLARES_METHOD → arena_components.advanced_chat_component.IBattleSessionProvider.updateVehicleQuickShellChanger (Runtime class dictionary)
- arena_components.advanced_chat_component.IBattleSessionProvider — DECLARES_PROPERTY → arena_components.advanced_chat_component.IBattleSessionProvider.arenaVisitor (Runtime property descriptor)
- arena_components.advanced_chat_component.IBattleSessionProvider — DECLARES_PROPERTY → arena_components.advanced_chat_component.IBattleSessionProvider.battleCache (Runtime property descriptor)
- arena_components.advanced_chat_component.IBattleSessionProvider — DECLARES_PROPERTY → arena_components.advanced_chat_component.IBattleSessionProvider.dynamic (Runtime property descriptor)
- arena_components.advanced_chat_component.IBattleSessionProvider — DECLARES_PROPERTY → arena_components.advanced_chat_component.IBattleSessionProvider.invitations (Runtime property descriptor)
- arena_components.advanced_chat_component.IBattleSessionProvider — DECLARES_PROPERTY → arena_components.advanced_chat_component.IBattleSessionProvider.isReplayPlaying (Runtime property descriptor)
- arena_components.advanced_chat_component.IBattleSessionProvider — DECLARES_PROPERTY → arena_components.advanced_chat_component.IBattleSessionProvider.shared (Runtime property descriptor)
- arena_components.advanced_chat_component.IBattleSessionProvider — INHERITS → __builtin__.object (Runtime class __bases__)
- arena_components.advanced_chat_component.MESSENGER_COMMAND_TYPE — INHERITS → __builtin__.object (Runtime class __bases__)
- arena_components.advanced_chat_component.MarkerInFocus — DECLARES_METHOD → arena_components.advanced_chat_component.MarkerInFocus.isFocused (Runtime class dictionary)
- arena_components.advanced_chat_component.MarkerInFocus — INHERITS → arena_components.advanced_chat_component.MarkerInFocus (Runtime class __bases__)
- arena_components.advanced_chat_component.MarkerType — DECLARES_METHOD → arena_components.advanced_chat_component.MarkerType.getEnumValueByName (Runtime class dictionary)
- arena_components.advanced_chat_component.MarkerType — INHERITS → enum.Enum (Runtime class __bases__)
- arena_components.advanced_chat_component.OrderedDict — DECLARES_METHOD → arena_components.advanced_chat_component.OrderedDict.clear (Runtime class dictionary)
- arena_components.advanced_chat_component.OrderedDict — DECLARES_METHOD → arena_components.advanced_chat_component.OrderedDict.copy (Runtime class dictionary)
- arena_components.advanced_chat_component.OrderedDict — DECLARES_METHOD → arena_components.advanced_chat_component.OrderedDict.fromkeys (Runtime class dictionary)
- arena_components.advanced_chat_component.OrderedDict — DECLARES_METHOD → arena_components.advanced_chat_component.OrderedDict.items (Runtime class dictionary)
- arena_components.advanced_chat_component.OrderedDict — DECLARES_METHOD → arena_components.advanced_chat_component.OrderedDict.iteritems (Runtime class dictionary)
- arena_components.advanced_chat_component.OrderedDict — DECLARES_METHOD → arena_components.advanced_chat_component.OrderedDict.iterkeys (Runtime class dictionary)
- arena_components.advanced_chat_component.OrderedDict — DECLARES_METHOD → arena_components.advanced_chat_component.OrderedDict.itervalues (Runtime class dictionary)
- arena_components.advanced_chat_component.OrderedDict — DECLARES_METHOD → arena_components.advanced_chat_component.OrderedDict.keys (Runtime class dictionary)
- arena_components.advanced_chat_component.OrderedDict — DECLARES_METHOD → arena_components.advanced_chat_component.OrderedDict.move_to_end (Runtime class dictionary)
- arena_components.advanced_chat_component.OrderedDict — DECLARES_METHOD → arena_components.advanced_chat_component.OrderedDict.pop (Runtime class dictionary)
- arena_components.advanced_chat_component.OrderedDict — DECLARES_METHOD → arena_components.advanced_chat_component.OrderedDict.popitem (Runtime class dictionary)
- arena_components.advanced_chat_component.OrderedDict — DECLARES_METHOD → arena_components.advanced_chat_component.OrderedDict.setdefault (Runtime class dictionary)
- arena_components.advanced_chat_component.OrderedDict — DECLARES_METHOD → arena_components.advanced_chat_component.OrderedDict.update (Runtime class dictionary)
- arena_components.advanced_chat_component.OrderedDict — DECLARES_METHOD → arena_components.advanced_chat_component.OrderedDict.values (Runtime class dictionary)
- arena_components.advanced_chat_component.OrderedDict — INHERITS → __builtin__.dict (Runtime class __bases__)
- arena_components.advanced_chat_component.OrderedDict — INHERITS → _abcoll.MutableMapping (Runtime class __bases__)
- arena_components.advanced_chat_component.ReplyState — INHERITS → enum.Enum (Runtime class __bases__)
- arena_components.advanced_chat_component.USER_ACTION_ID — INHERITS → __builtin__.object (Runtime class __bases__)
- arena_components.advanced_chat_component.VEHICLE_VIEW_STATE — INHERITS → __builtin__.object (Runtime class __bases__)
- arena_components.advanced_chat_component._ACTIONS — DECLARES_METHOD → arena_components.advanced_chat_component._ACTIONS.adminChatCommandFromActionID (Runtime class dictionary)
- arena_components.advanced_chat_component._ACTIONS — DECLARES_METHOD → arena_components.advanced_chat_component._ACTIONS.battleChatCommandFromActionID (Runtime class dictionary)
- arena_components.advanced_chat_component._ACTIONS — DECLARES_METHOD → arena_components.advanced_chat_component._ACTIONS.getActionName (Runtime class dictionary)
- arena_components.advanced_chat_component._ACTIONS — DECLARES_METHOD → arena_components.advanced_chat_component._ACTIONS.isBattleChatAction (Runtime class dictionary)
- arena_components.advanced_chat_component._ACTIONS — DECLARES_METHOD → arena_components.advanced_chat_component._ACTIONS.isChatActionSusceptibleToBan (Runtime class dictionary)
- arena_components.advanced_chat_component._ACTIONS — DECLARES_METHOD → arena_components.advanced_chat_component._ACTIONS.isRateLimitedBroadcastFromClient (Runtime class dictionary)
- arena_components.advanced_chat_component._ACTIONS — DECLARES_METHOD → arena_components.advanced_chat_component._ACTIONS.isUnitChatAction (Runtime class dictionary)
- arena_components.advanced_chat_component._ACTIONS — DECLARES_METHOD → arena_components.advanced_chat_component._ACTIONS.unitChatCommandFromActionID (Runtime class dictionary)
- arena_components.advanced_chat_component.defaultdict — INHERITS → __builtin__.dict (Runtime class __bases__)
- arena_components.advanced_chat_component.partial — INHERITS → __builtin__.object (Runtime class __bases__)
- arena_components.advanced_chat_component — EXPOSES_RUNTIME_INSTANCE → BWLogging.BWLogger (Instance found in module global namespace)
- arena_components.advanced_chat_component — EXPOSES_RUNTIME_INSTANCE → PlayerEvents._PlayerEvents (Instance found in module global namespace)
- arena_components.advanced_chat_component — EXPOSES_RUNTIME_INSTANCE → battleground.location_point_manager.LocationPointManager (Instance found in module global namespace)
- arena_components.advanced_chat_component — IMPORTS → BigWorld (Runtime module namespace reference)
- arena_components.advanced_chat_component — IMPORTS → gui.battle_control.avatar_getter (Runtime module namespace reference)
- arena_components.advanced_chat_component — IMPORTS → helpers.CallbackDelayer (Runtime module namespace reference)
- arena_components.advanced_chat_component — IMPORTS → helpers.dependency (Runtime module namespace reference)
- arena_components.advanced_chat_component — IMPORTS → helpers.i18n (Runtime module namespace reference)
- arena_components.advanced_chat_component — IMPORTS → logging (Runtime module namespace reference)
- arena_components.advanced_chat_component — IMPORTS → messenger.MessengerEntry (Runtime module namespace reference)
- arena_components.advanced_chat_component — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T11:47:27Z | runtime_introspection | Read-only REPL inventory: 185 symbols and 178 relationships.
