# last_stand.arena_components.ls_advanced_chat_component runtime API

- Module: last_stand.arena_components.ls_advanced_chat_component
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:59:01Z
- Symbols: 123
- Resources: 0

## Runtime symbols

### last_stand.arena_components.ls_advanced_chat_component

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 21, 
  "attribute_names": [
    "AdvancedChatComponent", 
    "BATTLE_CHAT_COMMAND_NAMES", 
    "BATTLE_CTRL_ID", 
    "BigWorld", 
    "ChatCommandChange", 
    "EMPTY_CHAT_CMD_FLAG", 
    "EMPTY_STATE", 
    "IBattleSessionProvider", 
    "LSAdvancedChatComponent", 
    "LSMarkerComponentNames", 
    "LS_BATTLE_CHAT_COMMANDS", 
    "LS_OBELISK_ACTIVE_TIME", 
    "MarkerType", 
    "_ACTIONS", 
    "_actionMarkerByComponents", 
    "absolute_import", 
    "avatar_getter", 
    "dependency", 
    "g_locationPointManager", 
    "partial", 
    "viewitems"
  ]
}

### last_stand.arena_components.ls_advanced_chat_component.AdvancedChatComponent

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

### last_stand.arena_components.ls_advanced_chat_component.AdvancedChatComponent._addCommandToList

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.arena_components.ls_advanced_chat_component.AdvancedChatComponent", 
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

### last_stand.arena_components.ls_advanced_chat_component.AdvancedChatComponent._addEpicBattleEventListeners

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.arena_components.ls_advanced_chat_component.AdvancedChatComponent", 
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

### last_stand.arena_components.ls_advanced_chat_component.AdvancedChatComponent._addEventListeners

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.arena_components.ls_advanced_chat_component.AdvancedChatComponent", 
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

### last_stand.arena_components.ls_advanced_chat_component.AdvancedChatComponent._addPositiveMarkerAboveCreator

- Kind: method
- Signature: (self, vehicleMarkerID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.arena_components.ls_advanced_chat_component.AdvancedChatComponent", 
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

### last_stand.arena_components.ls_advanced_chat_component.AdvancedChatComponent._addReplyToCommandList

- Kind: method
- Signature: (self, replierVehicleID, targetID, repliedToCommandID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.arena_components.ls_advanced_chat_component.AdvancedChatComponent", 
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

### last_stand.arena_components.ls_advanced_chat_component.AdvancedChatComponent._chatCommandsUpdated

- Kind: method
- Signature: (self, cmdMarkerType, cmdTargetID, cmdID, senderVehID, typeOfUpdate)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.arena_components.ls_advanced_chat_component.AdvancedChatComponent", 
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

### last_stand.arena_components.ls_advanced_chat_component.AdvancedChatComponent._checkTemporarySticky

- Kind: method
- Signature: (self, commandID, targetID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.arena_components.ls_advanced_chat_component.AdvancedChatComponent", 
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

### last_stand.arena_components.ls_advanced_chat_component.AdvancedChatComponent._getActionMarker

- Kind: method
- Signature: (self, cmdID, cmdTargetID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.arena_components.ls_advanced_chat_component.AdvancedChatComponent", 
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

### last_stand.arena_components.ls_advanced_chat_component.AdvancedChatComponent._getCommandCreatorVehID

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.arena_components.ls_advanced_chat_component.AdvancedChatComponent", 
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

### last_stand.arena_components.ls_advanced_chat_component.AdvancedChatComponent._getCorrectReplyCommandName

- Kind: method
- Signature: (self, targetID, replyActionName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.arena_components.ls_advanced_chat_component.AdvancedChatComponent", 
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

### last_stand.arena_components.ls_advanced_chat_component.AdvancedChatComponent._getTargetIDForCommandName

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.arena_components.ls_advanced_chat_component.AdvancedChatComponent", 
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

### last_stand.arena_components.ls_advanced_chat_component.AdvancedChatComponent._getUniqueCallbackID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.arena_components.ls_advanced_chat_component.AdvancedChatComponent", 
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

### last_stand.arena_components.ls_advanced_chat_component.AdvancedChatComponent._handleBaseCommand

- Kind: method
- Signature: (self, commandName, cmdCreatorID, cmdID, cmdTargetID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.arena_components.ls_advanced_chat_component.AdvancedChatComponent", 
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

### last_stand.arena_components.ls_advanced_chat_component.AdvancedChatComponent._handleCancelReply

- Kind: method
- Signature: (self, cmd)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.arena_components.ls_advanced_chat_component.AdvancedChatComponent", 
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

### last_stand.arena_components.ls_advanced_chat_component.AdvancedChatComponent._handleClearChatCommands

- Kind: method
- Signature: (self, cmd)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.arena_components.ls_advanced_chat_component.AdvancedChatComponent", 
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

### last_stand.arena_components.ls_advanced_chat_component.AdvancedChatComponent._handleMark3DPosition

- Kind: method
- Signature: (self, commandTargetID, creatorVehicleID, commandID, commandName, commandDuration, cmd)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.arena_components.ls_advanced_chat_component.AdvancedChatComponent", 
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

### last_stand.arena_components.ls_advanced_chat_component.AdvancedChatComponent._handleObjectiveCommand

- Kind: method
- Signature: (self, commandName, cmdCreatorID, cmd)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.arena_components.ls_advanced_chat_component.AdvancedChatComponent", 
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

### last_stand.arena_components.ls_advanced_chat_component.AdvancedChatComponent._handleRegularCommand

- Kind: method
- Signature: (self, cmd)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.arena_components.ls_advanced_chat_component.AdvancedChatComponent", 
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

### last_stand.arena_components.ls_advanced_chat_component.AdvancedChatComponent._handleReply

- Kind: method
- Signature: (self, cmd)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.arena_components.ls_advanced_chat_component.AdvancedChatComponent", 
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

### last_stand.arena_components.ls_advanced_chat_component.AdvancedChatComponent._handleServerLocationCommand

- Kind: method
- Signature: (self, cmd)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.arena_components.ls_advanced_chat_component.AdvancedChatComponent", 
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

### last_stand.arena_components.ls_advanced_chat_component.AdvancedChatComponent._handleTargetPointCommand

- Kind: method
- Signature: (self, targetID, senderID, commandID, cmdName, cmd)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.arena_components.ls_advanced_chat_component.AdvancedChatComponent", 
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

### last_stand.arena_components.ls_advanced_chat_component.AdvancedChatComponent._handleVehicleCommand

- Kind: method
- Signature: (self, targetID, senderID, commandID, cmd)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.arena_components.ls_advanced_chat_component.AdvancedChatComponent", 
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

### last_stand.arena_components.ls_advanced_chat_component.AdvancedChatComponent._isAliveVehicle

- Kind: method
- Signature: (self, vehicleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.arena_components.ls_advanced_chat_component.AdvancedChatComponent", 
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

### last_stand.arena_components.ls_advanced_chat_component.AdvancedChatComponent._isLastPrebattleMarkerOwner

- Kind: method
- Signature: (cls, cmdMarkerType, cmdID, commandData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.arena_components.ls_advanced_chat_component.AdvancedChatComponent", 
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

### last_stand.arena_components.ls_advanced_chat_component.AdvancedChatComponent._isPrebattleWaypoint

- Kind: method
- Signature: (cmdMarkerType, cmdID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.arena_components.ls_advanced_chat_component.AdvancedChatComponent", 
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

### last_stand.arena_components.ls_advanced_chat_component.AdvancedChatComponent._me_onBattleUserActionReceived

- Kind: method
- Signature: (self, actionID, user)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.arena_components.ls_advanced_chat_component.AdvancedChatComponent", 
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

### last_stand.arena_components.ls_advanced_chat_component.AdvancedChatComponent._notifyReplyCommandUpdate

- Kind: method
- Signature: (self, targetID, replierVehicleID, commandID, oldReplyCount, newReplycount)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.arena_components.ls_advanced_chat_component.AdvancedChatComponent", 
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

### last_stand.arena_components.ls_advanced_chat_component.AdvancedChatComponent._onArenaVehicleKilled

- Kind: method
- Signature: (self, targetID, attackerID, equipmentID, reason, numVehiclesAffected)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.arena_components.ls_advanced_chat_component.AdvancedChatComponent", 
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

### last_stand.arena_components.ls_advanced_chat_component.AdvancedChatComponent._onAvatarBecomeNonPlayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.arena_components.ls_advanced_chat_component.AdvancedChatComponent", 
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

### last_stand.arena_components.ls_advanced_chat_component.AdvancedChatComponent._onAvatarBecomePlayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.arena_components.ls_advanced_chat_component.AdvancedChatComponent", 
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

### last_stand.arena_components.ls_advanced_chat_component.AdvancedChatComponent._onAvatarReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.arena_components.ls_advanced_chat_component.AdvancedChatComponent", 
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

### last_stand.arena_components.ls_advanced_chat_component.AdvancedChatComponent._onBattleCommunicationsSettingsChanged

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.arena_components.ls_advanced_chat_component.AdvancedChatComponent", 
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

### last_stand.arena_components.ls_advanced_chat_component.AdvancedChatComponent._onCommandReceived

- Kind: method
- Signature: (self, cmd)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.arena_components.ls_advanced_chat_component.AdvancedChatComponent", 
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

### last_stand.arena_components.ls_advanced_chat_component.AdvancedChatComponent._onDestructibleEntityStateChanged

- Kind: method
- Signature: (self, entityID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.arena_components.ls_advanced_chat_component.AdvancedChatComponent", 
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

### last_stand.arena_components.ls_advanced_chat_component.AdvancedChatComponent._onSectorBaseCaptured

- Kind: method
- Signature: (self, baseId, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.arena_components.ls_advanced_chat_component.AdvancedChatComponent", 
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

### last_stand.arena_components.ls_advanced_chat_component.AdvancedChatComponent._onServerCommandReceived

- Kind: method
- Signature: (self, cmd)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.arena_components.ls_advanced_chat_component.AdvancedChatComponent", 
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

### last_stand.arena_components.ls_advanced_chat_component.AdvancedChatComponent._onVehicleMarkerRemoved

- Kind: method
- Signature: (self, vehicleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.arena_components.ls_advanced_chat_component.AdvancedChatComponent", 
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

### last_stand.arena_components.ls_advanced_chat_component.AdvancedChatComponent._onVehicleStateUpdated

- Kind: method
- Signature: (self, state, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.arena_components.ls_advanced_chat_component.AdvancedChatComponent", 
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

### last_stand.arena_components.ls_advanced_chat_component.AdvancedChatComponent._removeActiveCommands

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.arena_components.ls_advanced_chat_component.AdvancedChatComponent", 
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

### last_stand.arena_components.ls_advanced_chat_component.AdvancedChatComponent._removeActualTargetIfDestroyed

- Kind: method
- Signature: (self, commands, playerVehID, targetID, markerType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.arena_components.ls_advanced_chat_component.AdvancedChatComponent", 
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

### last_stand.arena_components.ls_advanced_chat_component.AdvancedChatComponent._removeCommandMarkerCB

- Kind: method
- Signature: (self, removeCommandID, removeCommandTargetID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.arena_components.ls_advanced_chat_component.AdvancedChatComponent", 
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

### last_stand.arena_components.ls_advanced_chat_component.AdvancedChatComponent._removeEpicBattleEventsListeners

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.arena_components.ls_advanced_chat_component.AdvancedChatComponent", 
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

### last_stand.arena_components.ls_advanced_chat_component.AdvancedChatComponent._removeEventListenersAndClear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.arena_components.ls_advanced_chat_component.AdvancedChatComponent", 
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

### last_stand.arena_components.ls_advanced_chat_component.AdvancedChatComponent._removeReplyContributionFromPlayer

- Kind: method
- Signature: (self, replierVehID, newTargetType, newTargetID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.arena_components.ls_advanced_chat_component.AdvancedChatComponent", 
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

### last_stand.arena_components.ls_advanced_chat_component.AdvancedChatComponent._setFocusedOnMarker

- Kind: method
- Signature: (self, targetID, markerType, repliedToCommandID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.arena_components.ls_advanced_chat_component.AdvancedChatComponent", 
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

### last_stand.arena_components.ls_advanced_chat_component.AdvancedChatComponent._setInFocusCB

- Kind: method
- Signature: (self, commandID, commandTargetID, markerType, isOneShot, isTemporary)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.arena_components.ls_advanced_chat_component.AdvancedChatComponent", 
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

### last_stand.arena_components.ls_advanced_chat_component.AdvancedChatComponent._tryRemovalOfPreviousLocationCommands

- Kind: method
- Signature: (self, ucmdCreatorID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.arena_components.ls_advanced_chat_component.AdvancedChatComponent", 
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

### last_stand.arena_components.ls_advanced_chat_component.AdvancedChatComponent._tryRemovingCommandFromMarker

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.arena_components.ls_advanced_chat_component.AdvancedChatComponent", 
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

### last_stand.arena_components.ls_advanced_chat_component.AdvancedChatComponent.activate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.arena_components.ls_advanced_chat_component.AdvancedChatComponent", 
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

### last_stand.arena_components.ls_advanced_chat_component.AdvancedChatComponent.deactivate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.arena_components.ls_advanced_chat_component.AdvancedChatComponent", 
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

### last_stand.arena_components.ls_advanced_chat_component.AdvancedChatComponent.getCommandDataForTargetIDAndMarkerType

- Kind: method
- Signature: (self, targetID, targetMarkerType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.arena_components.ls_advanced_chat_component.AdvancedChatComponent", 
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

### last_stand.arena_components.ls_advanced_chat_component.AdvancedChatComponent.getReplyStateForTargetIDAndMarkerType

- Kind: method
- Signature: (self, targetID, targetMarkerType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.arena_components.ls_advanced_chat_component.AdvancedChatComponent", 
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

### last_stand.arena_components.ls_advanced_chat_component.AdvancedChatComponent.isTargetAllyCommittedToMe

- Kind: method
- Signature: (self, targetID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.arena_components.ls_advanced_chat_component.AdvancedChatComponent", 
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

### last_stand.arena_components.ls_advanced_chat_component.AdvancedChatComponent.removeActualTargetIfDestroyed

- Kind: method
- Signature: (self, targetID, markerType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.arena_components.ls_advanced_chat_component.AdvancedChatComponent", 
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

### last_stand.arena_components.ls_advanced_chat_component.BATTLE_CHAT_COMMAND_NAMES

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

### last_stand.arena_components.ls_advanced_chat_component.BATTLE_CTRL_ID

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "LS_BATTLE_GUI_CTRL", 
    "LS_VOIP_CTRL", 
    "_extra_attrs"
  ], 
  "bases": [
    "gui.battle_control.battle_constants.BATTLE_CTRL_ID", 
    "constants_utils.ConstInjector"
  ]
}

### last_stand.arena_components.ls_advanced_chat_component.ChatCommandChange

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

### last_stand.arena_components.ls_advanced_chat_component.EMPTY_CHAT_CMD_FLAG

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### last_stand.arena_components.ls_advanced_chat_component.EMPTY_STATE

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### last_stand.arena_components.ls_advanced_chat_component.IBattleSessionProvider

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

### last_stand.arena_components.ls_advanced_chat_component.IBattleSessionProvider.addArenaCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.arena_components.ls_advanced_chat_component.IBattleSessionProvider", 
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

### last_stand.arena_components.ls_advanced_chat_component.IBattleSessionProvider.addHitDirection

- Kind: method
- Signature: (self, hitDirYaw, attackerID, damage, isBlocked, critFlags, isHighExplosive, damagedID, attackReasonID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.arena_components.ls_advanced_chat_component.IBattleSessionProvider", 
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

### last_stand.arena_components.ls_advanced_chat_component.IBattleSessionProvider.addViewComponent

- Kind: method
- Signature: (self, componentID, component, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.arena_components.ls_advanced_chat_component.IBattleSessionProvider", 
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

### last_stand.arena_components.ls_advanced_chat_component.IBattleSessionProvider.arenaVisitor

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.arena_components.ls_advanced_chat_component.IBattleSessionProvider"
}

### last_stand.arena_components.ls_advanced_chat_component.IBattleSessionProvider.battleCache

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.arena_components.ls_advanced_chat_component.IBattleSessionProvider"
}

### last_stand.arena_components.ls_advanced_chat_component.IBattleSessionProvider.dynamic

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.arena_components.ls_advanced_chat_component.IBattleSessionProvider"
}

### last_stand.arena_components.ls_advanced_chat_component.IBattleSessionProvider.exit

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.arena_components.ls_advanced_chat_component.IBattleSessionProvider", 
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

### last_stand.arena_components.ls_advanced_chat_component.IBattleSessionProvider.getArenaDP

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.arena_components.ls_advanced_chat_component.IBattleSessionProvider", 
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

### last_stand.arena_components.ls_advanced_chat_component.IBattleSessionProvider.getCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.arena_components.ls_advanced_chat_component.IBattleSessionProvider", 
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

### last_stand.arena_components.ls_advanced_chat_component.IBattleSessionProvider.getExitResult

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.arena_components.ls_advanced_chat_component.IBattleSessionProvider", 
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

### last_stand.arena_components.ls_advanced_chat_component.IBattleSessionProvider.handleContexChatCommand

- Kind: method
- Signature: (self, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.arena_components.ls_advanced_chat_component.IBattleSessionProvider", 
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

### last_stand.arena_components.ls_advanced_chat_component.IBattleSessionProvider.handleShortcutChatCommand

- Kind: method
- Signature: (self, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.arena_components.ls_advanced_chat_component.IBattleSessionProvider", 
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

### last_stand.arena_components.ls_advanced_chat_component.IBattleSessionProvider.invalidateVehicleState

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.arena_components.ls_advanced_chat_component.IBattleSessionProvider", 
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

### last_stand.arena_components.ls_advanced_chat_component.IBattleSessionProvider.invitations

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.arena_components.ls_advanced_chat_component.IBattleSessionProvider"
}

### last_stand.arena_components.ls_advanced_chat_component.IBattleSessionProvider.isReplayPlaying

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.arena_components.ls_advanced_chat_component.IBattleSessionProvider"
}

### last_stand.arena_components.ls_advanced_chat_component.IBattleSessionProvider.movingToRespawnBase

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.arena_components.ls_advanced_chat_component.IBattleSessionProvider", 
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

### last_stand.arena_components.ls_advanced_chat_component.IBattleSessionProvider.registerViewComponents

- Kind: method
- Signature: (self, *data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.arena_components.ls_advanced_chat_component.IBattleSessionProvider", 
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

### last_stand.arena_components.ls_advanced_chat_component.IBattleSessionProvider.registerViewComponentsCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.arena_components.ls_advanced_chat_component.IBattleSessionProvider", 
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

### last_stand.arena_components.ls_advanced_chat_component.IBattleSessionProvider.removeArenaCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.arena_components.ls_advanced_chat_component.IBattleSessionProvider", 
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

### last_stand.arena_components.ls_advanced_chat_component.IBattleSessionProvider.removeViewComponent

- Kind: method
- Signature: (self, componentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.arena_components.ls_advanced_chat_component.IBattleSessionProvider", 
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

### last_stand.arena_components.ls_advanced_chat_component.IBattleSessionProvider.repairPointAction

- Kind: method
- Signature: (self, repairPointIndex, action, nextActionTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.arena_components.ls_advanced_chat_component.IBattleSessionProvider", 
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

### last_stand.arena_components.ls_advanced_chat_component.IBattleSessionProvider.sendRequest

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.arena_components.ls_advanced_chat_component.IBattleSessionProvider", 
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

### last_stand.arena_components.ls_advanced_chat_component.IBattleSessionProvider.setPlayerVehicle

- Kind: method
- Signature: (self, vID, vDesc)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.arena_components.ls_advanced_chat_component.IBattleSessionProvider", 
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

### last_stand.arena_components.ls_advanced_chat_component.IBattleSessionProvider.setVehicleHealth

- Kind: method
- Signature: (self, isPlayerVehicle, vehicleID, newHealth, attackerID, attackReasonID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.arena_components.ls_advanced_chat_component.IBattleSessionProvider", 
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

### last_stand.arena_components.ls_advanced_chat_component.IBattleSessionProvider.shared

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.arena_components.ls_advanced_chat_component.IBattleSessionProvider"
}

### last_stand.arena_components.ls_advanced_chat_component.IBattleSessionProvider.start

- Kind: method
- Signature: (self, setup)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.arena_components.ls_advanced_chat_component.IBattleSessionProvider", 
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

### last_stand.arena_components.ls_advanced_chat_component.IBattleSessionProvider.startVehicleVisual

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.arena_components.ls_advanced_chat_component.IBattleSessionProvider", 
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

### last_stand.arena_components.ls_advanced_chat_component.IBattleSessionProvider.stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.arena_components.ls_advanced_chat_component.IBattleSessionProvider", 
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

### last_stand.arena_components.ls_advanced_chat_component.IBattleSessionProvider.stopVehicleVisual

- Kind: method
- Signature: (self, vehicleID, isPlayerVehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.arena_components.ls_advanced_chat_component.IBattleSessionProvider", 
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

### last_stand.arena_components.ls_advanced_chat_component.IBattleSessionProvider.switchToPostmortem

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.arena_components.ls_advanced_chat_component.IBattleSessionProvider", 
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

### last_stand.arena_components.ls_advanced_chat_component.IBattleSessionProvider.switchVehicle

- Kind: method
- Signature: (self, vehicleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.arena_components.ls_advanced_chat_component.IBattleSessionProvider", 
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

### last_stand.arena_components.ls_advanced_chat_component.IBattleSessionProvider.updateAvatarPrivateStats

- Kind: method
- Signature: (self, stats)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.arena_components.ls_advanced_chat_component.IBattleSessionProvider", 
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

### last_stand.arena_components.ls_advanced_chat_component.IBattleSessionProvider.updateObservedVehicleData

- Kind: method
- Signature: (self, vID, extraData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.arena_components.ls_advanced_chat_component.IBattleSessionProvider", 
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

### last_stand.arena_components.ls_advanced_chat_component.IBattleSessionProvider.updateVehicleEffects

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.arena_components.ls_advanced_chat_component.IBattleSessionProvider", 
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

### last_stand.arena_components.ls_advanced_chat_component.IBattleSessionProvider.updateVehicleQuickShellChanger

- Kind: method
- Signature: (self, isActive)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.arena_components.ls_advanced_chat_component.IBattleSessionProvider", 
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

### last_stand.arena_components.ls_advanced_chat_component.LSAdvancedChatComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "_chatCommandsUpdated", 
    "_cleanObeliskCommandVehicle", 
    "_cleanObeliskCommands", 
    "_getActionMarker", 
    "_handleRegularCommand", 
    "_removeEventListenersAndClear", 
    "cleanup", 
    "guiSessionProvider", 
    "lsBattleGuiCtrl"
  ], 
  "bases": [
    "arena_components.advanced_chat_component.AdvancedChatComponent"
  ]
}

### last_stand.arena_components.ls_advanced_chat_component.LSAdvancedChatComponent._chatCommandsUpdated

- Kind: method
- Signature: (self, cmdMarkerType, cmdTargetID, cmdID, senderVehID, typeOfUpdate)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.arena_components.ls_advanced_chat_component.LSAdvancedChatComponent", 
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
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/arena_components/ls_advanced_chat_component.py", 
    "first_line": 108, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.arena_components.ls_advanced_chat_component.LSAdvancedChatComponent._cleanObeliskCommandVehicle

- Kind: method
- Signature: (self, senderID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.arena_components.ls_advanced_chat_component.LSAdvancedChatComponent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "senderID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/arena_components/ls_advanced_chat_component.py", 
    "first_line": 124, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.arena_components.ls_advanced_chat_component.LSAdvancedChatComponent._cleanObeliskCommands

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.arena_components.ls_advanced_chat_component.LSAdvancedChatComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/arena_components/ls_advanced_chat_component.py", 
    "first_line": 133, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.arena_components.ls_advanced_chat_component.LSAdvancedChatComponent._getActionMarker

- Kind: method
- Signature: (self, cmdID, cmdTargetID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.arena_components.ls_advanced_chat_component.LSAdvancedChatComponent", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "cmdID", 
      "cmdTargetID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/arena_components/ls_advanced_chat_component.py", 
    "first_line": 68, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.arena_components.ls_advanced_chat_component.LSAdvancedChatComponent._handleRegularCommand

- Kind: method
- Signature: (self, cmd)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.arena_components.ls_advanced_chat_component.LSAdvancedChatComponent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "cmd"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/arena_components/ls_advanced_chat_component.py", 
    "first_line": 82, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.arena_components.ls_advanced_chat_component.LSAdvancedChatComponent._removeEventListenersAndClear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.arena_components.ls_advanced_chat_component.LSAdvancedChatComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/arena_components/ls_advanced_chat_component.py", 
    "first_line": 37, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.arena_components.ls_advanced_chat_component.LSAdvancedChatComponent.cleanup

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.arena_components.ls_advanced_chat_component.LSAdvancedChatComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/arena_components/ls_advanced_chat_component.py", 
    "first_line": 43, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.arena_components.ls_advanced_chat_component.LSAdvancedChatComponent.lsBattleGuiCtrl

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.arena_components.ls_advanced_chat_component.LSAdvancedChatComponent"
}

### last_stand.arena_components.ls_advanced_chat_component.LSMarkerComponentNames

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "ALL", 
    "CAMP", 
    "MAGNUS"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### last_stand.arena_components.ls_advanced_chat_component.LS_BATTLE_CHAT_COMMANDS

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "LS_OBELISK", 
    "LS_OBELISK_HELP"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### last_stand.arena_components.ls_advanced_chat_component.LS_OBELISK_ACTIVE_TIME

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.float"
}

### last_stand.arena_components.ls_advanced_chat_component.MarkerType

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

### last_stand.arena_components.ls_advanced_chat_component.MarkerType.getEnumValueByName

- Kind: method
- Signature: (markerTypeName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.arena_components.ls_advanced_chat_component.MarkerType", 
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

### last_stand.arena_components.ls_advanced_chat_component._ACTIONS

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

### last_stand.arena_components.ls_advanced_chat_component._ACTIONS.adminChatCommandFromActionID

- Kind: method
- Signature: (actionID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.arena_components.ls_advanced_chat_component._ACTIONS", 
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

### last_stand.arena_components.ls_advanced_chat_component._ACTIONS.battleChatCommandFromActionID

- Kind: method
- Signature: (actionID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.arena_components.ls_advanced_chat_component._ACTIONS", 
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

### last_stand.arena_components.ls_advanced_chat_component._ACTIONS.getActionName

- Kind: method
- Signature: (actionID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.arena_components.ls_advanced_chat_component._ACTIONS", 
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

### last_stand.arena_components.ls_advanced_chat_component._ACTIONS.isBattleChatAction

- Kind: method
- Signature: (actionID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.arena_components.ls_advanced_chat_component._ACTIONS", 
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

### last_stand.arena_components.ls_advanced_chat_component._ACTIONS.isChatActionSusceptibleToBan

- Kind: method
- Signature: (actionID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.arena_components.ls_advanced_chat_component._ACTIONS", 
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

### last_stand.arena_components.ls_advanced_chat_component._ACTIONS.isRateLimitedBroadcastFromClient

- Kind: method
- Signature: (actionID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.arena_components.ls_advanced_chat_component._ACTIONS", 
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

### last_stand.arena_components.ls_advanced_chat_component._ACTIONS.isUnitChatAction

- Kind: method
- Signature: (actionID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.arena_components.ls_advanced_chat_component._ACTIONS", 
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

### last_stand.arena_components.ls_advanced_chat_component._ACTIONS.unitChatCommandFromActionID

- Kind: method
- Signature: (actionID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.arena_components.ls_advanced_chat_component._ACTIONS", 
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

### last_stand.arena_components.ls_advanced_chat_component.g_locationPointManager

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

### last_stand.arena_components.ls_advanced_chat_component.partial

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

### last_stand.arena_components.ls_advanced_chat_component.viewitems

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

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- last_stand.arena_components.ls_advanced_chat_component.AdvancedChatComponent — DECLARES_METHOD → last_stand.arena_components.ls_advanced_chat_component.AdvancedChatComponent._addCommandToList (Runtime class dictionary)
- last_stand.arena_components.ls_advanced_chat_component.AdvancedChatComponent — DECLARES_METHOD → last_stand.arena_components.ls_advanced_chat_component.AdvancedChatComponent._addEpicBattleEventListeners (Runtime class dictionary)
- last_stand.arena_components.ls_advanced_chat_component.AdvancedChatComponent — DECLARES_METHOD → last_stand.arena_components.ls_advanced_chat_component.AdvancedChatComponent._addEventListeners (Runtime class dictionary)
- last_stand.arena_components.ls_advanced_chat_component.AdvancedChatComponent — DECLARES_METHOD → last_stand.arena_components.ls_advanced_chat_component.AdvancedChatComponent._addPositiveMarkerAboveCreator (Runtime class dictionary)
- last_stand.arena_components.ls_advanced_chat_component.AdvancedChatComponent — DECLARES_METHOD → last_stand.arena_components.ls_advanced_chat_component.AdvancedChatComponent._addReplyToCommandList (Runtime class dictionary)
- last_stand.arena_components.ls_advanced_chat_component.AdvancedChatComponent — DECLARES_METHOD → last_stand.arena_components.ls_advanced_chat_component.AdvancedChatComponent._chatCommandsUpdated (Runtime class dictionary)
- last_stand.arena_components.ls_advanced_chat_component.AdvancedChatComponent — DECLARES_METHOD → last_stand.arena_components.ls_advanced_chat_component.AdvancedChatComponent._checkTemporarySticky (Runtime class dictionary)
- last_stand.arena_components.ls_advanced_chat_component.AdvancedChatComponent — DECLARES_METHOD → last_stand.arena_components.ls_advanced_chat_component.AdvancedChatComponent._getActionMarker (Runtime class dictionary)
- last_stand.arena_components.ls_advanced_chat_component.AdvancedChatComponent — DECLARES_METHOD → last_stand.arena_components.ls_advanced_chat_component.AdvancedChatComponent._getCommandCreatorVehID (Runtime class dictionary)
- last_stand.arena_components.ls_advanced_chat_component.AdvancedChatComponent — DECLARES_METHOD → last_stand.arena_components.ls_advanced_chat_component.AdvancedChatComponent._getCorrectReplyCommandName (Runtime class dictionary)
- last_stand.arena_components.ls_advanced_chat_component.AdvancedChatComponent — DECLARES_METHOD → last_stand.arena_components.ls_advanced_chat_component.AdvancedChatComponent._getTargetIDForCommandName (Runtime class dictionary)
- last_stand.arena_components.ls_advanced_chat_component.AdvancedChatComponent — DECLARES_METHOD → last_stand.arena_components.ls_advanced_chat_component.AdvancedChatComponent._getUniqueCallbackID (Runtime class dictionary)
- last_stand.arena_components.ls_advanced_chat_component.AdvancedChatComponent — DECLARES_METHOD → last_stand.arena_components.ls_advanced_chat_component.AdvancedChatComponent._handleBaseCommand (Runtime class dictionary)
- last_stand.arena_components.ls_advanced_chat_component.AdvancedChatComponent — DECLARES_METHOD → last_stand.arena_components.ls_advanced_chat_component.AdvancedChatComponent._handleCancelReply (Runtime class dictionary)
- last_stand.arena_components.ls_advanced_chat_component.AdvancedChatComponent — DECLARES_METHOD → last_stand.arena_components.ls_advanced_chat_component.AdvancedChatComponent._handleClearChatCommands (Runtime class dictionary)
- last_stand.arena_components.ls_advanced_chat_component.AdvancedChatComponent — DECLARES_METHOD → last_stand.arena_components.ls_advanced_chat_component.AdvancedChatComponent._handleMark3DPosition (Runtime class dictionary)
- last_stand.arena_components.ls_advanced_chat_component.AdvancedChatComponent — DECLARES_METHOD → last_stand.arena_components.ls_advanced_chat_component.AdvancedChatComponent._handleObjectiveCommand (Runtime class dictionary)
- last_stand.arena_components.ls_advanced_chat_component.AdvancedChatComponent — DECLARES_METHOD → last_stand.arena_components.ls_advanced_chat_component.AdvancedChatComponent._handleRegularCommand (Runtime class dictionary)
- last_stand.arena_components.ls_advanced_chat_component.AdvancedChatComponent — DECLARES_METHOD → last_stand.arena_components.ls_advanced_chat_component.AdvancedChatComponent._handleReply (Runtime class dictionary)
- last_stand.arena_components.ls_advanced_chat_component.AdvancedChatComponent — DECLARES_METHOD → last_stand.arena_components.ls_advanced_chat_component.AdvancedChatComponent._handleServerLocationCommand (Runtime class dictionary)
- last_stand.arena_components.ls_advanced_chat_component.AdvancedChatComponent — DECLARES_METHOD → last_stand.arena_components.ls_advanced_chat_component.AdvancedChatComponent._handleTargetPointCommand (Runtime class dictionary)
- last_stand.arena_components.ls_advanced_chat_component.AdvancedChatComponent — DECLARES_METHOD → last_stand.arena_components.ls_advanced_chat_component.AdvancedChatComponent._handleVehicleCommand (Runtime class dictionary)
- last_stand.arena_components.ls_advanced_chat_component.AdvancedChatComponent — DECLARES_METHOD → last_stand.arena_components.ls_advanced_chat_component.AdvancedChatComponent._isAliveVehicle (Runtime class dictionary)
- last_stand.arena_components.ls_advanced_chat_component.AdvancedChatComponent — DECLARES_METHOD → last_stand.arena_components.ls_advanced_chat_component.AdvancedChatComponent._isLastPrebattleMarkerOwner (Runtime class dictionary)
- last_stand.arena_components.ls_advanced_chat_component.AdvancedChatComponent — DECLARES_METHOD → last_stand.arena_components.ls_advanced_chat_component.AdvancedChatComponent._isPrebattleWaypoint (Runtime class dictionary)
- last_stand.arena_components.ls_advanced_chat_component.AdvancedChatComponent — DECLARES_METHOD → last_stand.arena_components.ls_advanced_chat_component.AdvancedChatComponent._me_onBattleUserActionReceived (Runtime class dictionary)
- last_stand.arena_components.ls_advanced_chat_component.AdvancedChatComponent — DECLARES_METHOD → last_stand.arena_components.ls_advanced_chat_component.AdvancedChatComponent._notifyReplyCommandUpdate (Runtime class dictionary)
- last_stand.arena_components.ls_advanced_chat_component.AdvancedChatComponent — DECLARES_METHOD → last_stand.arena_components.ls_advanced_chat_component.AdvancedChatComponent._onArenaVehicleKilled (Runtime class dictionary)
- last_stand.arena_components.ls_advanced_chat_component.AdvancedChatComponent — DECLARES_METHOD → last_stand.arena_components.ls_advanced_chat_component.AdvancedChatComponent._onAvatarBecomeNonPlayer (Runtime class dictionary)
- last_stand.arena_components.ls_advanced_chat_component.AdvancedChatComponent — DECLARES_METHOD → last_stand.arena_components.ls_advanced_chat_component.AdvancedChatComponent._onAvatarBecomePlayer (Runtime class dictionary)
- last_stand.arena_components.ls_advanced_chat_component.AdvancedChatComponent — DECLARES_METHOD → last_stand.arena_components.ls_advanced_chat_component.AdvancedChatComponent._onAvatarReady (Runtime class dictionary)
- last_stand.arena_components.ls_advanced_chat_component.AdvancedChatComponent — DECLARES_METHOD → last_stand.arena_components.ls_advanced_chat_component.AdvancedChatComponent._onBattleCommunicationsSettingsChanged (Runtime class dictionary)
- last_stand.arena_components.ls_advanced_chat_component.AdvancedChatComponent — DECLARES_METHOD → last_stand.arena_components.ls_advanced_chat_component.AdvancedChatComponent._onCommandReceived (Runtime class dictionary)
- last_stand.arena_components.ls_advanced_chat_component.AdvancedChatComponent — DECLARES_METHOD → last_stand.arena_components.ls_advanced_chat_component.AdvancedChatComponent._onDestructibleEntityStateChanged (Runtime class dictionary)
- last_stand.arena_components.ls_advanced_chat_component.AdvancedChatComponent — DECLARES_METHOD → last_stand.arena_components.ls_advanced_chat_component.AdvancedChatComponent._onSectorBaseCaptured (Runtime class dictionary)
- last_stand.arena_components.ls_advanced_chat_component.AdvancedChatComponent — DECLARES_METHOD → last_stand.arena_components.ls_advanced_chat_component.AdvancedChatComponent._onServerCommandReceived (Runtime class dictionary)
- last_stand.arena_components.ls_advanced_chat_component.AdvancedChatComponent — DECLARES_METHOD → last_stand.arena_components.ls_advanced_chat_component.AdvancedChatComponent._onVehicleMarkerRemoved (Runtime class dictionary)
- last_stand.arena_components.ls_advanced_chat_component.AdvancedChatComponent — DECLARES_METHOD → last_stand.arena_components.ls_advanced_chat_component.AdvancedChatComponent._onVehicleStateUpdated (Runtime class dictionary)
- last_stand.arena_components.ls_advanced_chat_component.AdvancedChatComponent — DECLARES_METHOD → last_stand.arena_components.ls_advanced_chat_component.AdvancedChatComponent._removeActiveCommands (Runtime class dictionary)
- last_stand.arena_components.ls_advanced_chat_component.AdvancedChatComponent — DECLARES_METHOD → last_stand.arena_components.ls_advanced_chat_component.AdvancedChatComponent._removeActualTargetIfDestroyed (Runtime class dictionary)
- last_stand.arena_components.ls_advanced_chat_component.AdvancedChatComponent — DECLARES_METHOD → last_stand.arena_components.ls_advanced_chat_component.AdvancedChatComponent._removeCommandMarkerCB (Runtime class dictionary)
- last_stand.arena_components.ls_advanced_chat_component.AdvancedChatComponent — DECLARES_METHOD → last_stand.arena_components.ls_advanced_chat_component.AdvancedChatComponent._removeEpicBattleEventsListeners (Runtime class dictionary)
- last_stand.arena_components.ls_advanced_chat_component.AdvancedChatComponent — DECLARES_METHOD → last_stand.arena_components.ls_advanced_chat_component.AdvancedChatComponent._removeEventListenersAndClear (Runtime class dictionary)
- last_stand.arena_components.ls_advanced_chat_component.AdvancedChatComponent — DECLARES_METHOD → last_stand.arena_components.ls_advanced_chat_component.AdvancedChatComponent._removeReplyContributionFromPlayer (Runtime class dictionary)
- last_stand.arena_components.ls_advanced_chat_component.AdvancedChatComponent — DECLARES_METHOD → last_stand.arena_components.ls_advanced_chat_component.AdvancedChatComponent._setFocusedOnMarker (Runtime class dictionary)
- last_stand.arena_components.ls_advanced_chat_component.AdvancedChatComponent — DECLARES_METHOD → last_stand.arena_components.ls_advanced_chat_component.AdvancedChatComponent._setInFocusCB (Runtime class dictionary)
- last_stand.arena_components.ls_advanced_chat_component.AdvancedChatComponent — DECLARES_METHOD → last_stand.arena_components.ls_advanced_chat_component.AdvancedChatComponent._tryRemovalOfPreviousLocationCommands (Runtime class dictionary)
- last_stand.arena_components.ls_advanced_chat_component.AdvancedChatComponent — DECLARES_METHOD → last_stand.arena_components.ls_advanced_chat_component.AdvancedChatComponent._tryRemovingCommandFromMarker (Runtime class dictionary)
- last_stand.arena_components.ls_advanced_chat_component.AdvancedChatComponent — DECLARES_METHOD → last_stand.arena_components.ls_advanced_chat_component.AdvancedChatComponent.activate (Runtime class dictionary)
- last_stand.arena_components.ls_advanced_chat_component.AdvancedChatComponent — DECLARES_METHOD → last_stand.arena_components.ls_advanced_chat_component.AdvancedChatComponent.deactivate (Runtime class dictionary)
- last_stand.arena_components.ls_advanced_chat_component.AdvancedChatComponent — DECLARES_METHOD → last_stand.arena_components.ls_advanced_chat_component.AdvancedChatComponent.getCommandDataForTargetIDAndMarkerType (Runtime class dictionary)
- last_stand.arena_components.ls_advanced_chat_component.AdvancedChatComponent — DECLARES_METHOD → last_stand.arena_components.ls_advanced_chat_component.AdvancedChatComponent.getReplyStateForTargetIDAndMarkerType (Runtime class dictionary)
- last_stand.arena_components.ls_advanced_chat_component.AdvancedChatComponent — DECLARES_METHOD → last_stand.arena_components.ls_advanced_chat_component.AdvancedChatComponent.isTargetAllyCommittedToMe (Runtime class dictionary)
- last_stand.arena_components.ls_advanced_chat_component.AdvancedChatComponent — DECLARES_METHOD → last_stand.arena_components.ls_advanced_chat_component.AdvancedChatComponent.removeActualTargetIfDestroyed (Runtime class dictionary)
- last_stand.arena_components.ls_advanced_chat_component.AdvancedChatComponent — INHERITS → arena_component_system.client_arena_component_system.ClientArenaComponent (Runtime class __bases__)
- last_stand.arena_components.ls_advanced_chat_component.BATTLE_CHAT_COMMAND_NAMES — INHERITS → __builtin__.object (Runtime class __bases__)
- last_stand.arena_components.ls_advanced_chat_component.BATTLE_CTRL_ID — INHERITS → constants_utils.ConstInjector (Runtime class __bases__)
- last_stand.arena_components.ls_advanced_chat_component.BATTLE_CTRL_ID — INHERITS → gui.battle_control.battle_constants.BATTLE_CTRL_ID (Runtime class __bases__)
- last_stand.arena_components.ls_advanced_chat_component.ChatCommandChange — INHERITS → enum.Enum (Runtime class __bases__)
- last_stand.arena_components.ls_advanced_chat_component.IBattleSessionProvider — DECLARES_METHOD → last_stand.arena_components.ls_advanced_chat_component.IBattleSessionProvider.addArenaCtrl (Runtime class dictionary)
- last_stand.arena_components.ls_advanced_chat_component.IBattleSessionProvider — DECLARES_METHOD → last_stand.arena_components.ls_advanced_chat_component.IBattleSessionProvider.addHitDirection (Runtime class dictionary)
- last_stand.arena_components.ls_advanced_chat_component.IBattleSessionProvider — DECLARES_METHOD → last_stand.arena_components.ls_advanced_chat_component.IBattleSessionProvider.addViewComponent (Runtime class dictionary)
- last_stand.arena_components.ls_advanced_chat_component.IBattleSessionProvider — DECLARES_METHOD → last_stand.arena_components.ls_advanced_chat_component.IBattleSessionProvider.exit (Runtime class dictionary)
- last_stand.arena_components.ls_advanced_chat_component.IBattleSessionProvider — DECLARES_METHOD → last_stand.arena_components.ls_advanced_chat_component.IBattleSessionProvider.getArenaDP (Runtime class dictionary)
- last_stand.arena_components.ls_advanced_chat_component.IBattleSessionProvider — DECLARES_METHOD → last_stand.arena_components.ls_advanced_chat_component.IBattleSessionProvider.getCtx (Runtime class dictionary)
- last_stand.arena_components.ls_advanced_chat_component.IBattleSessionProvider — DECLARES_METHOD → last_stand.arena_components.ls_advanced_chat_component.IBattleSessionProvider.getExitResult (Runtime class dictionary)
- last_stand.arena_components.ls_advanced_chat_component.IBattleSessionProvider — DECLARES_METHOD → last_stand.arena_components.ls_advanced_chat_component.IBattleSessionProvider.handleContexChatCommand (Runtime class dictionary)
- last_stand.arena_components.ls_advanced_chat_component.IBattleSessionProvider — DECLARES_METHOD → last_stand.arena_components.ls_advanced_chat_component.IBattleSessionProvider.handleShortcutChatCommand (Runtime class dictionary)
- last_stand.arena_components.ls_advanced_chat_component.IBattleSessionProvider — DECLARES_METHOD → last_stand.arena_components.ls_advanced_chat_component.IBattleSessionProvider.invalidateVehicleState (Runtime class dictionary)
- last_stand.arena_components.ls_advanced_chat_component.IBattleSessionProvider — DECLARES_METHOD → last_stand.arena_components.ls_advanced_chat_component.IBattleSessionProvider.movingToRespawnBase (Runtime class dictionary)
- last_stand.arena_components.ls_advanced_chat_component.IBattleSessionProvider — DECLARES_METHOD → last_stand.arena_components.ls_advanced_chat_component.IBattleSessionProvider.registerViewComponents (Runtime class dictionary)
- last_stand.arena_components.ls_advanced_chat_component.IBattleSessionProvider — DECLARES_METHOD → last_stand.arena_components.ls_advanced_chat_component.IBattleSessionProvider.registerViewComponentsCtrl (Runtime class dictionary)
- last_stand.arena_components.ls_advanced_chat_component.IBattleSessionProvider — DECLARES_METHOD → last_stand.arena_components.ls_advanced_chat_component.IBattleSessionProvider.removeArenaCtrl (Runtime class dictionary)
- last_stand.arena_components.ls_advanced_chat_component.IBattleSessionProvider — DECLARES_METHOD → last_stand.arena_components.ls_advanced_chat_component.IBattleSessionProvider.removeViewComponent (Runtime class dictionary)
- last_stand.arena_components.ls_advanced_chat_component.IBattleSessionProvider — DECLARES_METHOD → last_stand.arena_components.ls_advanced_chat_component.IBattleSessionProvider.repairPointAction (Runtime class dictionary)
- last_stand.arena_components.ls_advanced_chat_component.IBattleSessionProvider — DECLARES_METHOD → last_stand.arena_components.ls_advanced_chat_component.IBattleSessionProvider.sendRequest (Runtime class dictionary)
- last_stand.arena_components.ls_advanced_chat_component.IBattleSessionProvider — DECLARES_METHOD → last_stand.arena_components.ls_advanced_chat_component.IBattleSessionProvider.setPlayerVehicle (Runtime class dictionary)
- last_stand.arena_components.ls_advanced_chat_component.IBattleSessionProvider — DECLARES_METHOD → last_stand.arena_components.ls_advanced_chat_component.IBattleSessionProvider.setVehicleHealth (Runtime class dictionary)
- last_stand.arena_components.ls_advanced_chat_component.IBattleSessionProvider — DECLARES_METHOD → last_stand.arena_components.ls_advanced_chat_component.IBattleSessionProvider.start (Runtime class dictionary)
- last_stand.arena_components.ls_advanced_chat_component.IBattleSessionProvider — DECLARES_METHOD → last_stand.arena_components.ls_advanced_chat_component.IBattleSessionProvider.startVehicleVisual (Runtime class dictionary)
- last_stand.arena_components.ls_advanced_chat_component.IBattleSessionProvider — DECLARES_METHOD → last_stand.arena_components.ls_advanced_chat_component.IBattleSessionProvider.stop (Runtime class dictionary)
- last_stand.arena_components.ls_advanced_chat_component.IBattleSessionProvider — DECLARES_METHOD → last_stand.arena_components.ls_advanced_chat_component.IBattleSessionProvider.stopVehicleVisual (Runtime class dictionary)
- last_stand.arena_components.ls_advanced_chat_component.IBattleSessionProvider — DECLARES_METHOD → last_stand.arena_components.ls_advanced_chat_component.IBattleSessionProvider.switchToPostmortem (Runtime class dictionary)
- last_stand.arena_components.ls_advanced_chat_component.IBattleSessionProvider — DECLARES_METHOD → last_stand.arena_components.ls_advanced_chat_component.IBattleSessionProvider.switchVehicle (Runtime class dictionary)
- last_stand.arena_components.ls_advanced_chat_component.IBattleSessionProvider — DECLARES_METHOD → last_stand.arena_components.ls_advanced_chat_component.IBattleSessionProvider.updateAvatarPrivateStats (Runtime class dictionary)
- last_stand.arena_components.ls_advanced_chat_component.IBattleSessionProvider — DECLARES_METHOD → last_stand.arena_components.ls_advanced_chat_component.IBattleSessionProvider.updateObservedVehicleData (Runtime class dictionary)
- last_stand.arena_components.ls_advanced_chat_component.IBattleSessionProvider — DECLARES_METHOD → last_stand.arena_components.ls_advanced_chat_component.IBattleSessionProvider.updateVehicleEffects (Runtime class dictionary)
- last_stand.arena_components.ls_advanced_chat_component.IBattleSessionProvider — DECLARES_METHOD → last_stand.arena_components.ls_advanced_chat_component.IBattleSessionProvider.updateVehicleQuickShellChanger (Runtime class dictionary)
- last_stand.arena_components.ls_advanced_chat_component.IBattleSessionProvider — DECLARES_PROPERTY → last_stand.arena_components.ls_advanced_chat_component.IBattleSessionProvider.arenaVisitor (Runtime property descriptor)
- last_stand.arena_components.ls_advanced_chat_component.IBattleSessionProvider — DECLARES_PROPERTY → last_stand.arena_components.ls_advanced_chat_component.IBattleSessionProvider.battleCache (Runtime property descriptor)
- last_stand.arena_components.ls_advanced_chat_component.IBattleSessionProvider — DECLARES_PROPERTY → last_stand.arena_components.ls_advanced_chat_component.IBattleSessionProvider.dynamic (Runtime property descriptor)
- last_stand.arena_components.ls_advanced_chat_component.IBattleSessionProvider — DECLARES_PROPERTY → last_stand.arena_components.ls_advanced_chat_component.IBattleSessionProvider.invitations (Runtime property descriptor)
- last_stand.arena_components.ls_advanced_chat_component.IBattleSessionProvider — DECLARES_PROPERTY → last_stand.arena_components.ls_advanced_chat_component.IBattleSessionProvider.isReplayPlaying (Runtime property descriptor)
- last_stand.arena_components.ls_advanced_chat_component.IBattleSessionProvider — DECLARES_PROPERTY → last_stand.arena_components.ls_advanced_chat_component.IBattleSessionProvider.shared (Runtime property descriptor)
- last_stand.arena_components.ls_advanced_chat_component.IBattleSessionProvider — INHERITS → __builtin__.object (Runtime class __bases__)
- last_stand.arena_components.ls_advanced_chat_component.LSAdvancedChatComponent — DECLARES_METHOD → last_stand.arena_components.ls_advanced_chat_component.LSAdvancedChatComponent._chatCommandsUpdated (Runtime class dictionary)
- last_stand.arena_components.ls_advanced_chat_component.LSAdvancedChatComponent — DECLARES_METHOD → last_stand.arena_components.ls_advanced_chat_component.LSAdvancedChatComponent._cleanObeliskCommandVehicle (Runtime class dictionary)
- last_stand.arena_components.ls_advanced_chat_component.LSAdvancedChatComponent — DECLARES_METHOD → last_stand.arena_components.ls_advanced_chat_component.LSAdvancedChatComponent._cleanObeliskCommands (Runtime class dictionary)
- last_stand.arena_components.ls_advanced_chat_component.LSAdvancedChatComponent — DECLARES_METHOD → last_stand.arena_components.ls_advanced_chat_component.LSAdvancedChatComponent._getActionMarker (Runtime class dictionary)
- last_stand.arena_components.ls_advanced_chat_component.LSAdvancedChatComponent — DECLARES_METHOD → last_stand.arena_components.ls_advanced_chat_component.LSAdvancedChatComponent._handleRegularCommand (Runtime class dictionary)
- last_stand.arena_components.ls_advanced_chat_component.LSAdvancedChatComponent — DECLARES_METHOD → last_stand.arena_components.ls_advanced_chat_component.LSAdvancedChatComponent._removeEventListenersAndClear (Runtime class dictionary)
- last_stand.arena_components.ls_advanced_chat_component.LSAdvancedChatComponent — DECLARES_METHOD → last_stand.arena_components.ls_advanced_chat_component.LSAdvancedChatComponent.cleanup (Runtime class dictionary)
- last_stand.arena_components.ls_advanced_chat_component.LSAdvancedChatComponent — DECLARES_PROPERTY → last_stand.arena_components.ls_advanced_chat_component.LSAdvancedChatComponent.lsBattleGuiCtrl (Runtime property descriptor)
- last_stand.arena_components.ls_advanced_chat_component.LSAdvancedChatComponent — INHERITS → arena_components.advanced_chat_component.AdvancedChatComponent (Runtime class __bases__)
- last_stand.arena_components.ls_advanced_chat_component.LSMarkerComponentNames — INHERITS → __builtin__.object (Runtime class __bases__)
- last_stand.arena_components.ls_advanced_chat_component.LS_BATTLE_CHAT_COMMANDS — INHERITS → __builtin__.object (Runtime class __bases__)
- last_stand.arena_components.ls_advanced_chat_component.MarkerType — DECLARES_METHOD → last_stand.arena_components.ls_advanced_chat_component.MarkerType.getEnumValueByName (Runtime class dictionary)
- last_stand.arena_components.ls_advanced_chat_component.MarkerType — INHERITS → enum.Enum (Runtime class __bases__)
- last_stand.arena_components.ls_advanced_chat_component._ACTIONS — DECLARES_METHOD → last_stand.arena_components.ls_advanced_chat_component._ACTIONS.adminChatCommandFromActionID (Runtime class dictionary)
- last_stand.arena_components.ls_advanced_chat_component._ACTIONS — DECLARES_METHOD → last_stand.arena_components.ls_advanced_chat_component._ACTIONS.battleChatCommandFromActionID (Runtime class dictionary)
- last_stand.arena_components.ls_advanced_chat_component._ACTIONS — DECLARES_METHOD → last_stand.arena_components.ls_advanced_chat_component._ACTIONS.getActionName (Runtime class dictionary)
- last_stand.arena_components.ls_advanced_chat_component._ACTIONS — DECLARES_METHOD → last_stand.arena_components.ls_advanced_chat_component._ACTIONS.isBattleChatAction (Runtime class dictionary)
- last_stand.arena_components.ls_advanced_chat_component._ACTIONS — DECLARES_METHOD → last_stand.arena_components.ls_advanced_chat_component._ACTIONS.isChatActionSusceptibleToBan (Runtime class dictionary)
- last_stand.arena_components.ls_advanced_chat_component._ACTIONS — DECLARES_METHOD → last_stand.arena_components.ls_advanced_chat_component._ACTIONS.isRateLimitedBroadcastFromClient (Runtime class dictionary)
- last_stand.arena_components.ls_advanced_chat_component._ACTIONS — DECLARES_METHOD → last_stand.arena_components.ls_advanced_chat_component._ACTIONS.isUnitChatAction (Runtime class dictionary)
- last_stand.arena_components.ls_advanced_chat_component._ACTIONS — DECLARES_METHOD → last_stand.arena_components.ls_advanced_chat_component._ACTIONS.unitChatCommandFromActionID (Runtime class dictionary)
- last_stand.arena_components.ls_advanced_chat_component.partial — INHERITS → __builtin__.object (Runtime class __bases__)
- last_stand.arena_components.ls_advanced_chat_component — EXPOSES_RUNTIME_INSTANCE → battleground.location_point_manager.LocationPointManager (Instance found in module global namespace)
- last_stand.arena_components.ls_advanced_chat_component — IMPORTS → BigWorld (Runtime module namespace reference)
- last_stand.arena_components.ls_advanced_chat_component — IMPORTS → gui.battle_control.avatar_getter (Runtime module namespace reference)
- last_stand.arena_components.ls_advanced_chat_component — IMPORTS → helpers.dependency (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:59:01Z | runtime_introspection | Read-only REPL inventory: 123 symbols and 121 relationships.
