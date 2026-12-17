# arena_components.player_type_specific_components runtime API

- Module: arena_components.player_type_specific_components
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T11:47:29Z
- Symbols: 178
- Resources: 0

## Runtime symbols

### arena_components.player_type_specific_components

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "AdvancedChatComponent", 
    "ArenaEquipmentComponent", 
    "EpicBattlePlayerDataComponent", 
    "EpicSectorWarningComponent", 
    "OvertimeComponent", 
    "PlayerDataComponent", 
    "absolute_import", 
    "collectAdvancedChatComponent", 
    "getDefaultComponents", 
    "getPlayerTypeSpecificComponentsForEpicBattle", 
    "getPlayerTypeSpecificComponentsForEpicRandom"
  ]
}

### arena_components.player_type_specific_components.AdvancedChatComponent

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

### arena_components.player_type_specific_components.AdvancedChatComponent._addCommandToList

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "arena_components.player_type_specific_components.AdvancedChatComponent", 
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

### arena_components.player_type_specific_components.AdvancedChatComponent._addEpicBattleEventListeners

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "arena_components.player_type_specific_components.AdvancedChatComponent", 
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

### arena_components.player_type_specific_components.AdvancedChatComponent._addEventListeners

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "arena_components.player_type_specific_components.AdvancedChatComponent", 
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

### arena_components.player_type_specific_components.AdvancedChatComponent._addPositiveMarkerAboveCreator

- Kind: method
- Signature: (self, vehicleMarkerID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "arena_components.player_type_specific_components.AdvancedChatComponent", 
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

### arena_components.player_type_specific_components.AdvancedChatComponent._addReplyToCommandList

- Kind: method
- Signature: (self, replierVehicleID, targetID, repliedToCommandID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "arena_components.player_type_specific_components.AdvancedChatComponent", 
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

### arena_components.player_type_specific_components.AdvancedChatComponent._chatCommandsUpdated

- Kind: method
- Signature: (self, cmdMarkerType, cmdTargetID, cmdID, senderVehID, typeOfUpdate)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "arena_components.player_type_specific_components.AdvancedChatComponent", 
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

### arena_components.player_type_specific_components.AdvancedChatComponent._checkTemporarySticky

- Kind: method
- Signature: (self, commandID, targetID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "arena_components.player_type_specific_components.AdvancedChatComponent", 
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

### arena_components.player_type_specific_components.AdvancedChatComponent._getActionMarker

- Kind: method
- Signature: (self, cmdID, cmdTargetID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "arena_components.player_type_specific_components.AdvancedChatComponent", 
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

### arena_components.player_type_specific_components.AdvancedChatComponent._getCommandCreatorVehID

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "arena_components.player_type_specific_components.AdvancedChatComponent", 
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

### arena_components.player_type_specific_components.AdvancedChatComponent._getCorrectReplyCommandName

- Kind: method
- Signature: (self, targetID, replyActionName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "arena_components.player_type_specific_components.AdvancedChatComponent", 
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

### arena_components.player_type_specific_components.AdvancedChatComponent._getTargetIDForCommandName

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "arena_components.player_type_specific_components.AdvancedChatComponent", 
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

### arena_components.player_type_specific_components.AdvancedChatComponent._getUniqueCallbackID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "arena_components.player_type_specific_components.AdvancedChatComponent", 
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

### arena_components.player_type_specific_components.AdvancedChatComponent._handleBaseCommand

- Kind: method
- Signature: (self, commandName, cmdCreatorID, cmdID, cmdTargetID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "arena_components.player_type_specific_components.AdvancedChatComponent", 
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

### arena_components.player_type_specific_components.AdvancedChatComponent._handleCancelReply

- Kind: method
- Signature: (self, cmd)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "arena_components.player_type_specific_components.AdvancedChatComponent", 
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

### arena_components.player_type_specific_components.AdvancedChatComponent._handleClearChatCommands

- Kind: method
- Signature: (self, cmd)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "arena_components.player_type_specific_components.AdvancedChatComponent", 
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

### arena_components.player_type_specific_components.AdvancedChatComponent._handleMark3DPosition

- Kind: method
- Signature: (self, commandTargetID, creatorVehicleID, commandID, commandName, commandDuration, cmd)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "arena_components.player_type_specific_components.AdvancedChatComponent", 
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

### arena_components.player_type_specific_components.AdvancedChatComponent._handleObjectiveCommand

- Kind: method
- Signature: (self, commandName, cmdCreatorID, cmd)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "arena_components.player_type_specific_components.AdvancedChatComponent", 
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

### arena_components.player_type_specific_components.AdvancedChatComponent._handleRegularCommand

- Kind: method
- Signature: (self, cmd)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "arena_components.player_type_specific_components.AdvancedChatComponent", 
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

### arena_components.player_type_specific_components.AdvancedChatComponent._handleReply

- Kind: method
- Signature: (self, cmd)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "arena_components.player_type_specific_components.AdvancedChatComponent", 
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

### arena_components.player_type_specific_components.AdvancedChatComponent._handleServerLocationCommand

- Kind: method
- Signature: (self, cmd)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "arena_components.player_type_specific_components.AdvancedChatComponent", 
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

### arena_components.player_type_specific_components.AdvancedChatComponent._handleTargetPointCommand

- Kind: method
- Signature: (self, targetID, senderID, commandID, cmdName, cmd)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "arena_components.player_type_specific_components.AdvancedChatComponent", 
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

### arena_components.player_type_specific_components.AdvancedChatComponent._handleVehicleCommand

- Kind: method
- Signature: (self, targetID, senderID, commandID, cmd)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "arena_components.player_type_specific_components.AdvancedChatComponent", 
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

### arena_components.player_type_specific_components.AdvancedChatComponent._isAliveVehicle

- Kind: method
- Signature: (self, vehicleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "arena_components.player_type_specific_components.AdvancedChatComponent", 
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

### arena_components.player_type_specific_components.AdvancedChatComponent._isLastPrebattleMarkerOwner

- Kind: method
- Signature: (cls, cmdMarkerType, cmdID, commandData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "arena_components.player_type_specific_components.AdvancedChatComponent", 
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

### arena_components.player_type_specific_components.AdvancedChatComponent._isPrebattleWaypoint

- Kind: method
- Signature: (cmdMarkerType, cmdID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "arena_components.player_type_specific_components.AdvancedChatComponent", 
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

### arena_components.player_type_specific_components.AdvancedChatComponent._me_onBattleUserActionReceived

- Kind: method
- Signature: (self, actionID, user)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "arena_components.player_type_specific_components.AdvancedChatComponent", 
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

### arena_components.player_type_specific_components.AdvancedChatComponent._notifyReplyCommandUpdate

- Kind: method
- Signature: (self, targetID, replierVehicleID, commandID, oldReplyCount, newReplycount)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "arena_components.player_type_specific_components.AdvancedChatComponent", 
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

### arena_components.player_type_specific_components.AdvancedChatComponent._onArenaVehicleKilled

- Kind: method
- Signature: (self, targetID, attackerID, equipmentID, reason, numVehiclesAffected)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "arena_components.player_type_specific_components.AdvancedChatComponent", 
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

### arena_components.player_type_specific_components.AdvancedChatComponent._onAvatarBecomeNonPlayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "arena_components.player_type_specific_components.AdvancedChatComponent", 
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

### arena_components.player_type_specific_components.AdvancedChatComponent._onAvatarBecomePlayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "arena_components.player_type_specific_components.AdvancedChatComponent", 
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

### arena_components.player_type_specific_components.AdvancedChatComponent._onAvatarReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "arena_components.player_type_specific_components.AdvancedChatComponent", 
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

### arena_components.player_type_specific_components.AdvancedChatComponent._onBattleCommunicationsSettingsChanged

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "arena_components.player_type_specific_components.AdvancedChatComponent", 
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

### arena_components.player_type_specific_components.AdvancedChatComponent._onCommandReceived

- Kind: method
- Signature: (self, cmd)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "arena_components.player_type_specific_components.AdvancedChatComponent", 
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

### arena_components.player_type_specific_components.AdvancedChatComponent._onDestructibleEntityStateChanged

- Kind: method
- Signature: (self, entityID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "arena_components.player_type_specific_components.AdvancedChatComponent", 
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

### arena_components.player_type_specific_components.AdvancedChatComponent._onSectorBaseCaptured

- Kind: method
- Signature: (self, baseId, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "arena_components.player_type_specific_components.AdvancedChatComponent", 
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

### arena_components.player_type_specific_components.AdvancedChatComponent._onServerCommandReceived

- Kind: method
- Signature: (self, cmd)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "arena_components.player_type_specific_components.AdvancedChatComponent", 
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

### arena_components.player_type_specific_components.AdvancedChatComponent._onVehicleMarkerRemoved

- Kind: method
- Signature: (self, vehicleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "arena_components.player_type_specific_components.AdvancedChatComponent", 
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

### arena_components.player_type_specific_components.AdvancedChatComponent._onVehicleStateUpdated

- Kind: method
- Signature: (self, state, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "arena_components.player_type_specific_components.AdvancedChatComponent", 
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

### arena_components.player_type_specific_components.AdvancedChatComponent._removeActiveCommands

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "arena_components.player_type_specific_components.AdvancedChatComponent", 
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

### arena_components.player_type_specific_components.AdvancedChatComponent._removeActualTargetIfDestroyed

- Kind: method
- Signature: (self, commands, playerVehID, targetID, markerType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "arena_components.player_type_specific_components.AdvancedChatComponent", 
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

### arena_components.player_type_specific_components.AdvancedChatComponent._removeCommandMarkerCB

- Kind: method
- Signature: (self, removeCommandID, removeCommandTargetID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "arena_components.player_type_specific_components.AdvancedChatComponent", 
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

### arena_components.player_type_specific_components.AdvancedChatComponent._removeEpicBattleEventsListeners

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "arena_components.player_type_specific_components.AdvancedChatComponent", 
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

### arena_components.player_type_specific_components.AdvancedChatComponent._removeEventListenersAndClear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "arena_components.player_type_specific_components.AdvancedChatComponent", 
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

### arena_components.player_type_specific_components.AdvancedChatComponent._removeReplyContributionFromPlayer

- Kind: method
- Signature: (self, replierVehID, newTargetType, newTargetID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "arena_components.player_type_specific_components.AdvancedChatComponent", 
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

### arena_components.player_type_specific_components.AdvancedChatComponent._setFocusedOnMarker

- Kind: method
- Signature: (self, targetID, markerType, repliedToCommandID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "arena_components.player_type_specific_components.AdvancedChatComponent", 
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

### arena_components.player_type_specific_components.AdvancedChatComponent._setInFocusCB

- Kind: method
- Signature: (self, commandID, commandTargetID, markerType, isOneShot, isTemporary)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "arena_components.player_type_specific_components.AdvancedChatComponent", 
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

### arena_components.player_type_specific_components.AdvancedChatComponent._tryRemovalOfPreviousLocationCommands

- Kind: method
- Signature: (self, ucmdCreatorID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "arena_components.player_type_specific_components.AdvancedChatComponent", 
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

### arena_components.player_type_specific_components.AdvancedChatComponent._tryRemovingCommandFromMarker

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "arena_components.player_type_specific_components.AdvancedChatComponent", 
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

### arena_components.player_type_specific_components.AdvancedChatComponent.activate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "arena_components.player_type_specific_components.AdvancedChatComponent", 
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

### arena_components.player_type_specific_components.AdvancedChatComponent.deactivate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "arena_components.player_type_specific_components.AdvancedChatComponent", 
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

### arena_components.player_type_specific_components.AdvancedChatComponent.getCommandDataForTargetIDAndMarkerType

- Kind: method
- Signature: (self, targetID, targetMarkerType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "arena_components.player_type_specific_components.AdvancedChatComponent", 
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

### arena_components.player_type_specific_components.AdvancedChatComponent.getReplyStateForTargetIDAndMarkerType

- Kind: method
- Signature: (self, targetID, targetMarkerType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "arena_components.player_type_specific_components.AdvancedChatComponent", 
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

### arena_components.player_type_specific_components.AdvancedChatComponent.isTargetAllyCommittedToMe

- Kind: method
- Signature: (self, targetID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "arena_components.player_type_specific_components.AdvancedChatComponent", 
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

### arena_components.player_type_specific_components.AdvancedChatComponent.removeActualTargetIfDestroyed

- Kind: method
- Signature: (self, targetID, markerType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "arena_components.player_type_specific_components.AdvancedChatComponent", 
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

### arena_components.player_type_specific_components.ArenaEquipmentComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 28, 
  "attribute_names": [
    "_ArenaEquipmentComponent__checkAffectComponent", 
    "_ArenaEquipmentComponent__doUpdateSmokePostEffect", 
    "_ArenaEquipmentComponent__dynamicObjectsCache", 
    "_ArenaEquipmentComponent__evaluateEffectSourceData", 
    "_ArenaEquipmentComponent__evaluateExposedData", 
    "_ArenaEquipmentComponent__getMotor", 
    "_ArenaEquipmentComponent__onCameraChanged", 
    "_ArenaEquipmentComponent__onSmokeScreenUpdated", 
    "_ArenaEquipmentComponent__onVehicleStateUpdated", 
    "_ArenaEquipmentComponent__removeEffect", 
    "_ArenaEquipmentComponent__restartEffectData", 
    "_ArenaEquipmentComponent__subscribe", 
    "_ArenaEquipmentComponent__unsubscribe", 
    "_ArenaEquipmentComponent__updateExposedToEffect", 
    "_ArenaEquipmentComponent__updateSmokePostEffect", 
    "_updateEffectSource", 
    "activate", 
    "deactivate", 
    "removeHealPoint", 
    "removeInspire", 
    "removeRepairPoint", 
    "sessionProvider", 
    "updateDebuff", 
    "updateHealOverTime", 
    "updateHealing", 
    "updateHealingSource", 
    "updateInspired", 
    "updateInspiringSource"
  ], 
  "bases": [
    "arena_component_system.client_arena_component_system.ClientArenaComponent", 
    "helpers.CallbackDelayer.CallbackDelayer"
  ]
}

### arena_components.player_type_specific_components.ArenaEquipmentComponent._ArenaEquipmentComponent__checkAffectComponent

- Kind: method
- Signature: (self, vehicleID, affectComponentType, isInfluenceZone)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "arena_components.player_type_specific_components.ArenaEquipmentComponent", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "vehicleID", 
      "affectComponentType", 
      "isInfluenceZone"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/arena_component_system/arena_equipment_component.py", 
    "first_line": 342, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### arena_components.player_type_specific_components.ArenaEquipmentComponent._ArenaEquipmentComponent__doUpdateSmokePostEffect

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "arena_components.player_type_specific_components.ArenaEquipmentComponent", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/arena_component_system/arena_equipment_component.py", 
    "first_line": 594, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### arena_components.player_type_specific_components.ArenaEquipmentComponent._ArenaEquipmentComponent__evaluateEffectSourceData

- Kind: method
- Signature: (self, data, period, effect)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "arena_components.player_type_specific_components.ArenaEquipmentComponent", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "data", 
      "period", 
      "effect"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/arena_component_system/arena_equipment_component.py", 
    "first_line": 503, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### arena_components.player_type_specific_components.ArenaEquipmentComponent._ArenaEquipmentComponent__evaluateExposedData

- Kind: method
- Signature: (self, data, period, effect)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "arena_components.player_type_specific_components.ArenaEquipmentComponent", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "data", 
      "period", 
      "effect"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/arena_component_system/arena_equipment_component.py", 
    "first_line": 467, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### arena_components.player_type_specific_components.ArenaEquipmentComponent._ArenaEquipmentComponent__getMotor

- Kind: method
- Signature: (self, vehicleId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "arena_components.player_type_specific_components.ArenaEquipmentComponent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicleId"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/arena_component_system/arena_equipment_component.py", 
    "first_line": 560, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### arena_components.player_type_specific_components.ArenaEquipmentComponent._ArenaEquipmentComponent__onCameraChanged

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "arena_components.player_type_specific_components.ArenaEquipmentComponent", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "ctrlMode", 
      "_"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client_common/arena_component_system/arena_equipment_component.py", 
    "first_line": 587, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### arena_components.player_type_specific_components.ArenaEquipmentComponent._ArenaEquipmentComponent__onSmokeScreenUpdated

- Kind: method
- Signature: (self, args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "arena_components.player_type_specific_components.ArenaEquipmentComponent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "args"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/arena_component_system/arena_equipment_component.py", 
    "first_line": 569, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### arena_components.player_type_specific_components.ArenaEquipmentComponent._ArenaEquipmentComponent__onVehicleStateUpdated

- Kind: method
- Signature: (self, state, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "arena_components.player_type_specific_components.ArenaEquipmentComponent", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "state", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/arena_component_system/arena_equipment_component.py", 
    "first_line": 583, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### arena_components.player_type_specific_components.ArenaEquipmentComponent._ArenaEquipmentComponent__removeEffect

- Kind: method
- Signature: (self, vehicleId, effect)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "arena_components.player_type_specific_components.ArenaEquipmentComponent", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "vehicleId", 
      "effect"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/arena_component_system/arena_equipment_component.py", 
    "first_line": 269, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### arena_components.player_type_specific_components.ArenaEquipmentComponent._ArenaEquipmentComponent__restartEffectData

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "arena_components.player_type_specific_components.ArenaEquipmentComponent", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "effectData", 
      "effect", 
      "isSource", 
      "atPeriod"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False", 
      ""
    ], 
    "filename": "scripts/client_common/arena_component_system/arena_equipment_component.py", 
    "first_line": 547, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### arena_components.player_type_specific_components.ArenaEquipmentComponent._ArenaEquipmentComponent__subscribe

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "arena_components.player_type_specific_components.ArenaEquipmentComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/arena_component_system/arena_equipment_component.py", 
    "first_line": 250, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### arena_components.player_type_specific_components.ArenaEquipmentComponent._ArenaEquipmentComponent__unsubscribe

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "arena_components.player_type_specific_components.ArenaEquipmentComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/arena_component_system/arena_equipment_component.py", 
    "first_line": 259, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### arena_components.player_type_specific_components.ArenaEquipmentComponent._ArenaEquipmentComponent__updateExposedToEffect

- Kind: method
- Signature: (self, vehicleID, senderKey, startTime, endTime, inactivationStartTime, inactivationEndTime, primary, equipmentID, effect, isInfluenceZone, inactivationSource)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "arena_components.player_type_specific_components.ArenaEquipmentComponent", 
  "signature_details": {
    "arg_count": 12, 
    "argument_names": [
      "self", 
      "vehicleID", 
      "senderKey", 
      "startTime", 
      "endTime", 
      "inactivationStartTime", 
      "inactivationEndTime", 
      "primary", 
      "equipmentID", 
      "effect", 
      "isInfluenceZone", 
      "inactivationSource"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/arena_component_system/arena_equipment_component.py", 
    "first_line": 295, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### arena_components.player_type_specific_components.ArenaEquipmentComponent._ArenaEquipmentComponent__updateSmokePostEffect

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "arena_components.player_type_specific_components.ArenaEquipmentComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/arena_component_system/arena_equipment_component.py", 
    "first_line": 590, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### arena_components.player_type_specific_components.ArenaEquipmentComponent._updateEffectSource

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "arena_components.player_type_specific_components.ArenaEquipmentComponent", 
  "signature_details": {
    "arg_count": 8, 
    "argument_names": [
      "self", 
      "vehicleID", 
      "startTime", 
      "endTime", 
      "inactivationDelay", 
      "effectSourceRadius", 
      "effect", 
      "equipmentID"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client_common/arena_component_system/arena_equipment_component.py", 
    "first_line": 372, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### arena_components.player_type_specific_components.ArenaEquipmentComponent.activate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "arena_components.player_type_specific_components.ArenaEquipmentComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/arena_component_system/arena_equipment_component.py", 
    "first_line": 209, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### arena_components.player_type_specific_components.ArenaEquipmentComponent.deactivate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "arena_components.player_type_specific_components.ArenaEquipmentComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/arena_component_system/arena_equipment_component.py", 
    "first_line": 232, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### arena_components.player_type_specific_components.ArenaEquipmentComponent.removeHealPoint

- Kind: method
- Signature: (self, vehicleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "arena_components.player_type_specific_components.ArenaEquipmentComponent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicleID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/arena_component_system/arena_equipment_component.py", 
    "first_line": 417, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### arena_components.player_type_specific_components.ArenaEquipmentComponent.removeInspire

- Kind: method
- Signature: (self, vehicleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "arena_components.player_type_specific_components.ArenaEquipmentComponent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicleID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/arena_component_system/arena_equipment_component.py", 
    "first_line": 413, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### arena_components.player_type_specific_components.ArenaEquipmentComponent.removeRepairPoint

- Kind: method
- Signature: (self, vehicleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "arena_components.player_type_specific_components.ArenaEquipmentComponent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicleID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/arena_component_system/arena_equipment_component.py", 
    "first_line": 420, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### arena_components.player_type_specific_components.ArenaEquipmentComponent.updateDebuff

- Kind: method
- Signature: (self, vehicleID, equipmentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "arena_components.player_type_specific_components.ArenaEquipmentComponent", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "vehicleID", 
      "equipmentID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/arena_component_system/arena_equipment_component.py", 
    "first_line": 444, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### arena_components.player_type_specific_components.ArenaEquipmentComponent.updateHealOverTime

- Kind: method
- Signature: (self, vehicleID, senderKey, startTime, endTime, inactivationStartTime, inactivationEndTime, isInfluenceZone)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "arena_components.player_type_specific_components.ArenaEquipmentComponent", 
  "signature_details": {
    "arg_count": 8, 
    "argument_names": [
      "self", 
      "vehicleID", 
      "senderKey", 
      "startTime", 
      "endTime", 
      "inactivationStartTime", 
      "inactivationEndTime", 
      "isInfluenceZone"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/arena_component_system/arena_equipment_component.py", 
    "first_line": 438, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### arena_components.player_type_specific_components.ArenaEquipmentComponent.updateHealing

- Kind: method
- Signature: (self, vehicleID, senderKey, startTime, endTime, inactivationStartTime, inactivationEndTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "arena_components.player_type_specific_components.ArenaEquipmentComponent", 
  "signature_details": {
    "arg_count": 7, 
    "argument_names": [
      "self", 
      "vehicleID", 
      "senderKey", 
      "startTime", 
      "endTime", 
      "inactivationStartTime", 
      "inactivationEndTime"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/arena_component_system/arena_equipment_component.py", 
    "first_line": 433, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### arena_components.player_type_specific_components.ArenaEquipmentComponent.updateHealingSource

- Kind: method
- Signature: (self, vehicleID, startTime, endTime, inactivationDelay, healingSourceRadius)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "arena_components.player_type_specific_components.ArenaEquipmentComponent", 
  "signature_details": {
    "arg_count": 6, 
    "argument_names": [
      "self", 
      "vehicleID", 
      "startTime", 
      "endTime", 
      "inactivationDelay", 
      "healingSourceRadius"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/arena_component_system/arena_equipment_component.py", 
    "first_line": 461, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### arena_components.player_type_specific_components.ArenaEquipmentComponent.updateInspired

- Kind: method
- Signature: (self, vehicleID, startTime, endTime, inactivationStartTime, inactivationEndTime, primary, equipmentID, inactivationSource)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "arena_components.player_type_specific_components.ArenaEquipmentComponent", 
  "signature_details": {
    "arg_count": 9, 
    "argument_names": [
      "self", 
      "vehicleID", 
      "startTime", 
      "endTime", 
      "inactivationStartTime", 
      "inactivationEndTime", 
      "primary", 
      "equipmentID", 
      "inactivationSource"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/arena_component_system/arena_equipment_component.py", 
    "first_line": 425, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### arena_components.player_type_specific_components.ArenaEquipmentComponent.updateInspiringSource

- Kind: method
- Signature: (self, vehicleID, startTime, endTime, inactivationDelay, inspireSourceRadius, equipmentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "arena_components.player_type_specific_components.ArenaEquipmentComponent", 
  "signature_details": {
    "arg_count": 7, 
    "argument_names": [
      "self", 
      "vehicleID", 
      "startTime", 
      "endTime", 
      "inactivationDelay", 
      "inspireSourceRadius", 
      "equipmentID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/arena_component_system/arena_equipment_component.py", 
    "first_line": 454, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### arena_components.player_type_specific_components.EpicBattlePlayerDataComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 40, 
  "attribute_names": [
    "_EpicBattlePlayerDataComponent__getHQSectorID", 
    "_EpicBattlePlayerDataComponent__getPlayerLives", 
    "_EpicBattlePlayerDataComponent__getPlayerSectorID", 
    "_EpicBattlePlayerDataComponent__getRespawnLane", 
    "_EpicBattlePlayerDataComponent__onFrontlineCenterOfMassUpdated", 
    "_EpicBattlePlayerDataComponent__onLiveUpdateTimerUpdated", 
    "_EpicBattlePlayerDataComponent__onLivesPerTeamGroupUpdated", 
    "_EpicBattlePlayerDataComponent__onPlayerOutOfLivesAdded", 
    "_EpicBattlePlayerDataComponent__onPlayerOutOfLivesDeleted", 
    "_EpicBattlePlayerDataComponent__onRespawnOffsetsUpdated", 
    "_EpicBattlePlayerDataComponent__updatePlayerOutOfLives", 
    "_EpicBattlePlayerDataComponent__vehiclePlayerSectorUpdated", 
    "_vehiclePlayerGroupsUpdated", 
    "activate", 
    "deactivate", 
    "getFrontlineCenters", 
    "getGameTimeToAddPerCapture", 
    "getGameTimeToAddWhenAllCaptured", 
    "getPhysicalLaneForVehicle", 
    "getPhysicalSectorForAllVehicles", 
    "getPhysicalSectorForVehicle", 
    "getPlayerGroupForPlayer", 
    "getPlayerGroupForVehicle", 
    "getPlayerInHQSector", 
    "getPlayerLivesForTeam", 
    "getPlayerLivesForTeamAndGroup", 
    "getPlayersForTeamAndGroup", 
    "getRespawnOffsetsForTeam", 
    "hqSectorID", 
    "physicalLane", 
    "physicalSectorGroup", 
    "playerLives", 
    "playerSectorID", 
    "playerXP", 
    "reinforcementTimer", 
    "respawnLane", 
    "setPhysicalLane", 
    "setPlayerLaneByPlayerGroups", 
    "setPlayerXP", 
    "setPurchasedAbilities"
  ], 
  "bases": [
    "arena_components.player_data_component.PlayerDataComponent"
  ]
}

### arena_components.player_type_specific_components.EpicBattlePlayerDataComponent._EpicBattlePlayerDataComponent__getHQSectorID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "arena_components.player_type_specific_components.EpicBattlePlayerDataComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/arena_components/epic_battle_player_data_component.py", 
    "first_line": 306, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### arena_components.player_type_specific_components.EpicBattlePlayerDataComponent._EpicBattlePlayerDataComponent__getPlayerLives

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "arena_components.player_type_specific_components.EpicBattlePlayerDataComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/arena_components/epic_battle_player_data_component.py", 
    "first_line": 256, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### arena_components.player_type_specific_components.EpicBattlePlayerDataComponent._EpicBattlePlayerDataComponent__getPlayerSectorID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "arena_components.player_type_specific_components.EpicBattlePlayerDataComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/arena_components/epic_battle_player_data_component.py", 
    "first_line": 278, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### arena_components.player_type_specific_components.EpicBattlePlayerDataComponent._EpicBattlePlayerDataComponent__getRespawnLane

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "arena_components.player_type_specific_components.EpicBattlePlayerDataComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/arena_components/epic_battle_player_data_component.py", 
    "first_line": 268, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### arena_components.player_type_specific_components.EpicBattlePlayerDataComponent._EpicBattlePlayerDataComponent__onFrontlineCenterOfMassUpdated

- Kind: method
- Signature: (self, args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "arena_components.player_type_specific_components.EpicBattlePlayerDataComponent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "args"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/arena_components/epic_battle_player_data_component.py", 
    "first_line": 361, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### arena_components.player_type_specific_components.EpicBattlePlayerDataComponent._EpicBattlePlayerDataComponent__onLiveUpdateTimerUpdated

- Kind: method
- Signature: (self, args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "arena_components.player_type_specific_components.EpicBattlePlayerDataComponent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "args"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/arena_components/epic_battle_player_data_component.py", 
    "first_line": 317, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### arena_components.player_type_specific_components.EpicBattlePlayerDataComponent._EpicBattlePlayerDataComponent__onLivesPerTeamGroupUpdated

- Kind: method
- Signature: (self, args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "arena_components.player_type_specific_components.EpicBattlePlayerDataComponent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "args"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/arena_components/epic_battle_player_data_component.py", 
    "first_line": 344, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### arena_components.player_type_specific_components.EpicBattlePlayerDataComponent._EpicBattlePlayerDataComponent__onPlayerOutOfLivesAdded

- Kind: method
- Signature: (self, args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "arena_components.player_type_specific_components.EpicBattlePlayerDataComponent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "args"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/arena_components/epic_battle_player_data_component.py", 
    "first_line": 367, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### arena_components.player_type_specific_components.EpicBattlePlayerDataComponent._EpicBattlePlayerDataComponent__onPlayerOutOfLivesDeleted

- Kind: method
- Signature: (self, args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "arena_components.player_type_specific_components.EpicBattlePlayerDataComponent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "args"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/arena_components/epic_battle_player_data_component.py", 
    "first_line": 370, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### arena_components.player_type_specific_components.EpicBattlePlayerDataComponent._EpicBattlePlayerDataComponent__onRespawnOffsetsUpdated

- Kind: method
- Signature: (self, args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "arena_components.player_type_specific_components.EpicBattlePlayerDataComponent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "args"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/arena_components/epic_battle_player_data_component.py", 
    "first_line": 364, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### arena_components.player_type_specific_components.EpicBattlePlayerDataComponent._EpicBattlePlayerDataComponent__updatePlayerOutOfLives

- Kind: method
- Signature: (self, playerList, hasRespawns)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "arena_components.player_type_specific_components.EpicBattlePlayerDataComponent", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "playerList", 
      "hasRespawns"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client/arena_components/epic_battle_player_data_component.py", 
    "first_line": 373, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### arena_components.player_type_specific_components.EpicBattlePlayerDataComponent._EpicBattlePlayerDataComponent__vehiclePlayerSectorUpdated

- Kind: method
- Signature: (self, args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "arena_components.player_type_specific_components.EpicBattlePlayerDataComponent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "args"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/arena_components/epic_battle_player_data_component.py", 
    "first_line": 322, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### arena_components.player_type_specific_components.EpicBattlePlayerDataComponent._vehiclePlayerGroupsUpdated

- Kind: method
- Signature: (self, args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "arena_components.player_type_specific_components.EpicBattlePlayerDataComponent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "args"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client/arena_components/epic_battle_player_data_component.py", 
    "first_line": 232, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### arena_components.player_type_specific_components.EpicBattlePlayerDataComponent.activate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "arena_components.player_type_specific_components.EpicBattlePlayerDataComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/arena_components/epic_battle_player_data_component.py", 
    "first_line": 67, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### arena_components.player_type_specific_components.EpicBattlePlayerDataComponent.deactivate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "arena_components.player_type_specific_components.EpicBattlePlayerDataComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/arena_components/epic_battle_player_data_component.py", 
    "first_line": 91, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### arena_components.player_type_specific_components.EpicBattlePlayerDataComponent.getFrontlineCenters

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "arena_components.player_type_specific_components.EpicBattlePlayerDataComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/arena_components/epic_battle_player_data_component.py", 
    "first_line": 138, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### arena_components.player_type_specific_components.EpicBattlePlayerDataComponent.getGameTimeToAddPerCapture

- Kind: method
- Signature: (self, idInPlayerGroup)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "arena_components.player_type_specific_components.EpicBattlePlayerDataComponent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "idInPlayerGroup"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/arena_components/epic_battle_player_data_component.py", 
    "first_line": 199, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### arena_components.player_type_specific_components.EpicBattlePlayerDataComponent.getGameTimeToAddWhenAllCaptured

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "arena_components.player_type_specific_components.EpicBattlePlayerDataComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/arena_components/epic_battle_player_data_component.py", 
    "first_line": 211, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### arena_components.player_type_specific_components.EpicBattlePlayerDataComponent.getPhysicalLaneForVehicle

- Kind: method
- Signature: (self, vehId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "arena_components.player_type_specific_components.EpicBattlePlayerDataComponent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehId"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/arena_components/epic_battle_player_data_component.py", 
    "first_line": 166, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### arena_components.player_type_specific_components.EpicBattlePlayerDataComponent.getPhysicalSectorForAllVehicles

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "arena_components.player_type_specific_components.EpicBattlePlayerDataComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/arena_components/epic_battle_player_data_component.py", 
    "first_line": 155, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### arena_components.player_type_specific_components.EpicBattlePlayerDataComponent.getPhysicalSectorForVehicle

- Kind: method
- Signature: (self, vehId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "arena_components.player_type_specific_components.EpicBattlePlayerDataComponent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehId"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/arena_components/epic_battle_player_data_component.py", 
    "first_line": 160, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### arena_components.player_type_specific_components.EpicBattlePlayerDataComponent.getPlayerGroupForPlayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "arena_components.player_type_specific_components.EpicBattlePlayerDataComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/arena_components/epic_battle_player_data_component.py", 
    "first_line": 227, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### arena_components.player_type_specific_components.EpicBattlePlayerDataComponent.getPlayerGroupForVehicle

- Kind: method
- Signature: (self, vId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "arena_components.player_type_specific_components.EpicBattlePlayerDataComponent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vId"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/arena_components/epic_battle_player_data_component.py", 
    "first_line": 221, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### arena_components.player_type_specific_components.EpicBattlePlayerDataComponent.getPlayerInHQSector

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "arena_components.player_type_specific_components.EpicBattlePlayerDataComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/arena_components/epic_battle_player_data_component.py", 
    "first_line": 151, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### arena_components.player_type_specific_components.EpicBattlePlayerDataComponent.getPlayerLivesForTeam

- Kind: method
- Signature: (self, teamId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "arena_components.player_type_specific_components.EpicBattlePlayerDataComponent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "teamId"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/arena_components/epic_battle_player_data_component.py", 
    "first_line": 109, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### arena_components.player_type_specific_components.EpicBattlePlayerDataComponent.getPlayerLivesForTeamAndGroup

- Kind: method
- Signature: (self, teamId, groupId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "arena_components.player_type_specific_components.EpicBattlePlayerDataComponent", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "teamId", 
      "groupId"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/arena_components/epic_battle_player_data_component.py", 
    "first_line": 130, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### arena_components.player_type_specific_components.EpicBattlePlayerDataComponent.getPlayersForTeamAndGroup

- Kind: method
- Signature: (self, teamId, groupId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "arena_components.player_type_specific_components.EpicBattlePlayerDataComponent", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "teamId", 
      "groupId"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/arena_components/epic_battle_player_data_component.py", 
    "first_line": 120, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### arena_components.player_type_specific_components.EpicBattlePlayerDataComponent.getRespawnOffsetsForTeam

- Kind: method
- Signature: (self, team)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "arena_components.player_type_specific_components.EpicBattlePlayerDataComponent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "team"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/arena_components/epic_battle_player_data_component.py", 
    "first_line": 143, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### arena_components.player_type_specific_components.EpicBattlePlayerDataComponent.hqSectorID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "arena_components.player_type_specific_components.EpicBattlePlayerDataComponent"
}

### arena_components.player_type_specific_components.EpicBattlePlayerDataComponent.physicalLane

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "arena_components.player_type_specific_components.EpicBattlePlayerDataComponent"
}

### arena_components.player_type_specific_components.EpicBattlePlayerDataComponent.physicalSectorGroup

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "arena_components.player_type_specific_components.EpicBattlePlayerDataComponent"
}

### arena_components.player_type_specific_components.EpicBattlePlayerDataComponent.playerLives

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "arena_components.player_type_specific_components.EpicBattlePlayerDataComponent"
}

### arena_components.player_type_specific_components.EpicBattlePlayerDataComponent.playerSectorID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "arena_components.player_type_specific_components.EpicBattlePlayerDataComponent"
}

### arena_components.player_type_specific_components.EpicBattlePlayerDataComponent.playerXP

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "arena_components.player_type_specific_components.EpicBattlePlayerDataComponent"
}

### arena_components.player_type_specific_components.EpicBattlePlayerDataComponent.reinforcementTimer

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "arena_components.player_type_specific_components.EpicBattlePlayerDataComponent"
}

### arena_components.player_type_specific_components.EpicBattlePlayerDataComponent.respawnLane

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "arena_components.player_type_specific_components.EpicBattlePlayerDataComponent"
}

### arena_components.player_type_specific_components.EpicBattlePlayerDataComponent.setPhysicalLane

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "arena_components.player_type_specific_components.EpicBattlePlayerDataComponent", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "lane", 
      "groupID", 
      "force"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/arena_components/epic_battle_player_data_component.py", 
    "first_line": 173, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### arena_components.player_type_specific_components.EpicBattlePlayerDataComponent.setPlayerLaneByPlayerGroups

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "arena_components.player_type_specific_components.EpicBattlePlayerDataComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/arena_components/epic_battle_player_data_component.py", 
    "first_line": 190, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### arena_components.player_type_specific_components.EpicBattlePlayerDataComponent.setPlayerXP

- Kind: method
- Signature: (self, xp)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "arena_components.player_type_specific_components.EpicBattlePlayerDataComponent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "xp"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/arena_components/epic_battle_player_data_component.py", 
    "first_line": 180, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### arena_components.player_type_specific_components.EpicBattlePlayerDataComponent.setPurchasedAbilities

- Kind: method
- Signature: (self, purchasedAbilities)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "arena_components.player_type_specific_components.EpicBattlePlayerDataComponent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "purchasedAbilities"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/arena_components/epic_battle_player_data_component.py", 
    "first_line": 184, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### arena_components.player_type_specific_components.EpicSectorWarningComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 23, 
  "attribute_names": [
    "_EpicSectorWarningComponent__calcEdgeLine", 
    "_EpicSectorWarningComponent__getNodeGeometry", 
    "_EpicSectorWarningComponent__onAvatarReady", 
    "_EpicSectorWarningComponent__onPlayerInProtectionZone", 
    "_EpicSectorWarningComponent__onPlayerSectorGroupChanged", 
    "_EpicSectorWarningComponent__onProtectionZoneActive", 
    "_EpicSectorWarningComponent__onProtectionZoneAdded", 
    "_EpicSectorWarningComponent__onSectorAdded", 
    "_EpicSectorWarningComponent__onSectorGroupTransitionTimeChanged", 
    "_EpicSectorWarningComponent__onSectorGroupUpdated", 
    "_EpicSectorWarningComponent__showEdgeState", 
    "_EpicSectorWarningComponent__showWarning", 
    "_EpicSectorWarningComponent__startCountdownTimer", 
    "_EpicSectorWarningComponent__tick", 
    "_EpicSectorWarningComponent__updateProtectionZone", 
    "activate", 
    "deactivate", 
    "destroy", 
    "edges", 
    "getEdgeByID", 
    "getEdgeIdsByNodeId", 
    "protectionZones", 
    "warnings"
  ], 
  "bases": [
    "arena_component_system.client_arena_component_system.ClientArenaComponent", 
    "helpers.CallbackDelayer.CallbackDelayer"
  ]
}

### arena_components.player_type_specific_components.EpicSectorWarningComponent._EpicSectorWarningComponent__calcEdgeLine

- Kind: method
- Signature: (self, nodeIdA, nodeIdB)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "arena_components.player_type_specific_components.EpicSectorWarningComponent", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "nodeIdA", 
      "nodeIdB"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/arena_component_system/epic_sector_warning_component.py", 
    "first_line": 410, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### arena_components.player_type_specific_components.EpicSectorWarningComponent._EpicSectorWarningComponent__getNodeGeometry

- Kind: method
- Signature: (self, nodeId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "arena_components.player_type_specific_components.EpicSectorWarningComponent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "nodeId"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/arena_component_system/epic_sector_warning_component.py", 
    "first_line": 458, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### arena_components.player_type_specific_components.EpicSectorWarningComponent._EpicSectorWarningComponent__onAvatarReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "arena_components.player_type_specific_components.EpicSectorWarningComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/arena_component_system/epic_sector_warning_component.py", 
    "first_line": 185, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### arena_components.player_type_specific_components.EpicSectorWarningComponent._EpicSectorWarningComponent__onPlayerInProtectionZone

- Kind: method
- Signature: (self, zoneId, isInZone)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "arena_components.player_type_specific_components.EpicSectorWarningComponent", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "zoneId", 
      "isInZone"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/arena_component_system/epic_sector_warning_component.py", 
    "first_line": 300, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### arena_components.player_type_specific_components.EpicSectorWarningComponent._EpicSectorWarningComponent__onPlayerSectorGroupChanged

- Kind: method
- Signature: (self, newNodeID, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "arena_components.player_type_specific_components.EpicSectorWarningComponent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "newNodeID"
    ], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "scripts/client_common/arena_component_system/epic_sector_warning_component.py", 
    "first_line": 320, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### arena_components.player_type_specific_components.EpicSectorWarningComponent._EpicSectorWarningComponent__onProtectionZoneActive

- Kind: method
- Signature: (self, zoneId, isActive)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "arena_components.player_type_specific_components.EpicSectorWarningComponent", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "zoneId", 
      "isActive"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/arena_component_system/epic_sector_warning_component.py", 
    "first_line": 296, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### arena_components.player_type_specific_components.EpicSectorWarningComponent._EpicSectorWarningComponent__onProtectionZoneAdded

- Kind: method
- Signature: (self, zoneId, position, bound)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "arena_components.player_type_specific_components.EpicSectorWarningComponent", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "zoneId", 
      "position", 
      "bound"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/arena_component_system/epic_sector_warning_component.py", 
    "first_line": 284, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### arena_components.player_type_specific_components.EpicSectorWarningComponent._EpicSectorWarningComponent__onSectorAdded

- Kind: method
- Signature: (self, sector, sectorGroup)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "arena_components.player_type_specific_components.EpicSectorWarningComponent", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "sector", 
      "sectorGroup"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client_common/arena_component_system/epic_sector_warning_component.py", 
    "first_line": 249, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### arena_components.player_type_specific_components.EpicSectorWarningComponent._EpicSectorWarningComponent__onSectorGroupTransitionTimeChanged

- Kind: method
- Signature: (self, sectorGroupId, oldTime, newTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "arena_components.player_type_specific_components.EpicSectorWarningComponent", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "sectorGroupId", 
      "oldTime", 
      "newTime"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/arena_component_system/epic_sector_warning_component.py", 
    "first_line": 464, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### arena_components.player_type_specific_components.EpicSectorWarningComponent._EpicSectorWarningComponent__onSectorGroupUpdated

- Kind: method
- Signature: (self, groupId, state, center, bounds)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "arena_components.player_type_specific_components.EpicSectorWarningComponent", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "groupId", 
      "state", 
      "center", 
      "bounds"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/arena_component_system/epic_sector_warning_component.py", 
    "first_line": 397, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### arena_components.player_type_specific_components.EpicSectorWarningComponent._EpicSectorWarningComponent__showEdgeState

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "arena_components.player_type_specific_components.EpicSectorWarningComponent", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "edgeId", 
      "edge", 
      "state", 
      "forceUpdate"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client_common/arena_component_system/epic_sector_warning_component.py", 
    "first_line": 374, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### arena_components.player_type_specific_components.EpicSectorWarningComponent._EpicSectorWarningComponent__showWarning

- Kind: method
- Signature: (self, fromNodeId, toNodeId, warningType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "arena_components.player_type_specific_components.EpicSectorWarningComponent", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "fromNodeId", 
      "toNodeId", 
      "warningType"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/arena_component_system/epic_sector_warning_component.py", 
    "first_line": 386, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### arena_components.player_type_specific_components.EpicSectorWarningComponent._EpicSectorWarningComponent__startCountdownTimer

- Kind: method
- Signature: (self, sectorGroupId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "arena_components.player_type_specific_components.EpicSectorWarningComponent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "sectorGroupId"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/arena_component_system/epic_sector_warning_component.py", 
    "first_line": 469, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### arena_components.player_type_specific_components.EpicSectorWarningComponent._EpicSectorWarningComponent__tick

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "arena_components.player_type_specific_components.EpicSectorWarningComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/arena_component_system/epic_sector_warning_component.py", 
    "first_line": 476, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### arena_components.player_type_specific_components.EpicSectorWarningComponent._EpicSectorWarningComponent__updateProtectionZone

- Kind: method
- Signature: (self, zoneId, isInZone, isZoneActive)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "arena_components.player_type_specific_components.EpicSectorWarningComponent", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "zoneId", 
      "isInZone", 
      "isZoneActive"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/arena_component_system/epic_sector_warning_component.py", 
    "first_line": 303, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### arena_components.player_type_specific_components.EpicSectorWarningComponent.activate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "arena_components.player_type_specific_components.EpicSectorWarningComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/arena_component_system/epic_sector_warning_component.py", 
    "first_line": 144, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### arena_components.player_type_specific_components.EpicSectorWarningComponent.deactivate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "arena_components.player_type_specific_components.EpicSectorWarningComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/arena_component_system/epic_sector_warning_component.py", 
    "first_line": 150, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### arena_components.player_type_specific_components.EpicSectorWarningComponent.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "arena_components.player_type_specific_components.EpicSectorWarningComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/arena_component_system/epic_sector_warning_component.py", 
    "first_line": 168, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### arena_components.player_type_specific_components.EpicSectorWarningComponent.edges

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "arena_components.player_type_specific_components.EpicSectorWarningComponent"
}

### arena_components.player_type_specific_components.EpicSectorWarningComponent.getEdgeByID

- Kind: method
- Signature: (self, edgeID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "arena_components.player_type_specific_components.EpicSectorWarningComponent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "edgeID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/arena_component_system/epic_sector_warning_component.py", 
    "first_line": 179, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### arena_components.player_type_specific_components.EpicSectorWarningComponent.getEdgeIdsByNodeId

- Kind: method
- Signature: (self, nodeId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "arena_components.player_type_specific_components.EpicSectorWarningComponent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "nodeId"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/arena_component_system/epic_sector_warning_component.py", 
    "first_line": 182, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### arena_components.player_type_specific_components.EpicSectorWarningComponent.protectionZones

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "arena_components.player_type_specific_components.EpicSectorWarningComponent"
}

### arena_components.player_type_specific_components.EpicSectorWarningComponent.warnings

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "arena_components.player_type_specific_components.EpicSectorWarningComponent"
}

### arena_components.player_type_specific_components.OvertimeComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "_OvertimeComponent__endOvertime", 
    "_OvertimeComponent__onDataChanged", 
    "_OvertimeComponent__onDurationUpdated", 
    "_OvertimeComponent__onEndTimeUpdated", 
    "_OvertimeComponent__startOvertime", 
    "activate", 
    "deactivate", 
    "destroy", 
    "duration", 
    "endTime", 
    "isActive"
  ], 
  "bases": [
    "arena_component_system.client_arena_component_system.ClientArenaComponent", 
    "helpers.CallbackDelayer.CallbackDelayer"
  ]
}

### arena_components.player_type_specific_components.OvertimeComponent._OvertimeComponent__endOvertime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "arena_components.player_type_specific_components.OvertimeComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/arena_component_system/overtime_component.py", 
    "first_line": 89, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### arena_components.player_type_specific_components.OvertimeComponent._OvertimeComponent__onDataChanged

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "arena_components.player_type_specific_components.OvertimeComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/arena_component_system/overtime_component.py", 
    "first_line": 61, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### arena_components.player_type_specific_components.OvertimeComponent._OvertimeComponent__onDurationUpdated

- Kind: method
- Signature: (self, duration)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "arena_components.player_type_specific_components.OvertimeComponent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "duration"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/arena_component_system/overtime_component.py", 
    "first_line": 53, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### arena_components.player_type_specific_components.OvertimeComponent._OvertimeComponent__onEndTimeUpdated

- Kind: method
- Signature: (self, endTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "arena_components.player_type_specific_components.OvertimeComponent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "endTime"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/arena_component_system/overtime_component.py", 
    "first_line": 57, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### arena_components.player_type_specific_components.OvertimeComponent._OvertimeComponent__startOvertime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "arena_components.player_type_specific_components.OvertimeComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/arena_component_system/overtime_component.py", 
    "first_line": 84, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### arena_components.player_type_specific_components.OvertimeComponent.activate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "arena_components.player_type_specific_components.OvertimeComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/arena_component_system/overtime_component.py", 
    "first_line": 35, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### arena_components.player_type_specific_components.OvertimeComponent.deactivate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "arena_components.player_type_specific_components.OvertimeComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/arena_component_system/overtime_component.py", 
    "first_line": 44, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### arena_components.player_type_specific_components.OvertimeComponent.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "arena_components.player_type_specific_components.OvertimeComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/arena_component_system/overtime_component.py", 
    "first_line": 49, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### arena_components.player_type_specific_components.OvertimeComponent.duration

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "arena_components.player_type_specific_components.OvertimeComponent"
}

### arena_components.player_type_specific_components.OvertimeComponent.endTime

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "arena_components.player_type_specific_components.OvertimeComponent"
}

### arena_components.player_type_specific_components.OvertimeComponent.isActive

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "arena_components.player_type_specific_components.OvertimeComponent"
}

### arena_components.player_type_specific_components.PlayerDataComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
  "attribute_names": [
    "_PlayerDataComponent__getPlayerGroups", 
    "_PlayerDataComponent__getPlayerRank", 
    "_PlayerDataComponent__onTeamRanksUpdated", 
    "_vehiclePlayerGroupsUpdated", 
    "activate", 
    "deactivate", 
    "getPlayerGroupForPlayer", 
    "getPlayerGroupForVehicle", 
    "getTresholdForRanks", 
    "playerGroups", 
    "playerGroupsEnabled", 
    "playerIngameRanksEnabled", 
    "playerRank"
  ], 
  "bases": [
    "arena_component_system.client_arena_component_system.ClientArenaComponent"
  ]
}

### arena_components.player_type_specific_components.PlayerDataComponent._PlayerDataComponent__getPlayerGroups

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "arena_components.player_type_specific_components.PlayerDataComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/arena_components/player_data_component.py", 
    "first_line": 126, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### arena_components.player_type_specific_components.PlayerDataComponent._PlayerDataComponent__getPlayerRank

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "arena_components.player_type_specific_components.PlayerDataComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/arena_components/player_data_component.py", 
    "first_line": 136, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### arena_components.player_type_specific_components.PlayerDataComponent._PlayerDataComponent__onTeamRanksUpdated

- Kind: method
- Signature: (self, args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "arena_components.player_type_specific_components.PlayerDataComponent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "args"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client/arena_components/player_data_component.py", 
    "first_line": 152, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### arena_components.player_type_specific_components.PlayerDataComponent._vehiclePlayerGroupsUpdated

- Kind: method
- Signature: (self, args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "arena_components.player_type_specific_components.PlayerDataComponent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "args"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client/arena_components/player_data_component.py", 
    "first_line": 111, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### arena_components.player_type_specific_components.PlayerDataComponent.activate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "arena_components.player_type_specific_components.PlayerDataComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/arena_components/player_data_component.py", 
    "first_line": 52, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### arena_components.player_type_specific_components.PlayerDataComponent.deactivate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "arena_components.player_type_specific_components.PlayerDataComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/arena_components/player_data_component.py", 
    "first_line": 65, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### arena_components.player_type_specific_components.PlayerDataComponent.getPlayerGroupForPlayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "arena_components.player_type_specific_components.PlayerDataComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/arena_components/player_data_component.py", 
    "first_line": 105, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### arena_components.player_type_specific_components.PlayerDataComponent.getPlayerGroupForVehicle

- Kind: method
- Signature: (self, vId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "arena_components.player_type_specific_components.PlayerDataComponent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vId"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/arena_components/player_data_component.py", 
    "first_line": 99, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### arena_components.player_type_specific_components.PlayerDataComponent.getTresholdForRanks

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "arena_components.player_type_specific_components.PlayerDataComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/arena_components/player_data_component.py", 
    "first_line": 81, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### arena_components.player_type_specific_components.PlayerDataComponent.playerGroups

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "arena_components.player_type_specific_components.PlayerDataComponent"
}

### arena_components.player_type_specific_components.PlayerDataComponent.playerGroupsEnabled

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "arena_components.player_type_specific_components.PlayerDataComponent"
}

### arena_components.player_type_specific_components.PlayerDataComponent.playerIngameRanksEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "arena_components.player_type_specific_components.PlayerDataComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/arena_components/player_data_component.py", 
    "first_line": 76, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### arena_components.player_type_specific_components.PlayerDataComponent.playerRank

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "arena_components.player_type_specific_components.PlayerDataComponent"
}

### arena_components.player_type_specific_components.collectAdvancedChatComponent

- Kind: function
- Signature: (bonusType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "bonusType"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/system_factory.py", 
    "first_line": 904, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### arena_components.player_type_specific_components.getDefaultComponents

- Kind: function
- Signature: (bonusType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "bonusType"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/arena_components/player_type_specific_components.py", 
    "first_line": 26, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### arena_components.player_type_specific_components.getPlayerTypeSpecificComponentsForEpicBattle

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/arena_components/player_type_specific_components.py", 
    "first_line": 18, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### arena_components.player_type_specific_components.getPlayerTypeSpecificComponentsForEpicRandom

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/arena_components/player_type_specific_components.py", 
    "first_line": 12, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- arena_components.player_type_specific_components.AdvancedChatComponent — DECLARES_METHOD → arena_components.player_type_specific_components.AdvancedChatComponent._addCommandToList (Runtime class dictionary)
- arena_components.player_type_specific_components.AdvancedChatComponent — DECLARES_METHOD → arena_components.player_type_specific_components.AdvancedChatComponent._addEpicBattleEventListeners (Runtime class dictionary)
- arena_components.player_type_specific_components.AdvancedChatComponent — DECLARES_METHOD → arena_components.player_type_specific_components.AdvancedChatComponent._addEventListeners (Runtime class dictionary)
- arena_components.player_type_specific_components.AdvancedChatComponent — DECLARES_METHOD → arena_components.player_type_specific_components.AdvancedChatComponent._addPositiveMarkerAboveCreator (Runtime class dictionary)
- arena_components.player_type_specific_components.AdvancedChatComponent — DECLARES_METHOD → arena_components.player_type_specific_components.AdvancedChatComponent._addReplyToCommandList (Runtime class dictionary)
- arena_components.player_type_specific_components.AdvancedChatComponent — DECLARES_METHOD → arena_components.player_type_specific_components.AdvancedChatComponent._chatCommandsUpdated (Runtime class dictionary)
- arena_components.player_type_specific_components.AdvancedChatComponent — DECLARES_METHOD → arena_components.player_type_specific_components.AdvancedChatComponent._checkTemporarySticky (Runtime class dictionary)
- arena_components.player_type_specific_components.AdvancedChatComponent — DECLARES_METHOD → arena_components.player_type_specific_components.AdvancedChatComponent._getActionMarker (Runtime class dictionary)
- arena_components.player_type_specific_components.AdvancedChatComponent — DECLARES_METHOD → arena_components.player_type_specific_components.AdvancedChatComponent._getCommandCreatorVehID (Runtime class dictionary)
- arena_components.player_type_specific_components.AdvancedChatComponent — DECLARES_METHOD → arena_components.player_type_specific_components.AdvancedChatComponent._getCorrectReplyCommandName (Runtime class dictionary)
- arena_components.player_type_specific_components.AdvancedChatComponent — DECLARES_METHOD → arena_components.player_type_specific_components.AdvancedChatComponent._getTargetIDForCommandName (Runtime class dictionary)
- arena_components.player_type_specific_components.AdvancedChatComponent — DECLARES_METHOD → arena_components.player_type_specific_components.AdvancedChatComponent._getUniqueCallbackID (Runtime class dictionary)
- arena_components.player_type_specific_components.AdvancedChatComponent — DECLARES_METHOD → arena_components.player_type_specific_components.AdvancedChatComponent._handleBaseCommand (Runtime class dictionary)
- arena_components.player_type_specific_components.AdvancedChatComponent — DECLARES_METHOD → arena_components.player_type_specific_components.AdvancedChatComponent._handleCancelReply (Runtime class dictionary)
- arena_components.player_type_specific_components.AdvancedChatComponent — DECLARES_METHOD → arena_components.player_type_specific_components.AdvancedChatComponent._handleClearChatCommands (Runtime class dictionary)
- arena_components.player_type_specific_components.AdvancedChatComponent — DECLARES_METHOD → arena_components.player_type_specific_components.AdvancedChatComponent._handleMark3DPosition (Runtime class dictionary)
- arena_components.player_type_specific_components.AdvancedChatComponent — DECLARES_METHOD → arena_components.player_type_specific_components.AdvancedChatComponent._handleObjectiveCommand (Runtime class dictionary)
- arena_components.player_type_specific_components.AdvancedChatComponent — DECLARES_METHOD → arena_components.player_type_specific_components.AdvancedChatComponent._handleRegularCommand (Runtime class dictionary)
- arena_components.player_type_specific_components.AdvancedChatComponent — DECLARES_METHOD → arena_components.player_type_specific_components.AdvancedChatComponent._handleReply (Runtime class dictionary)
- arena_components.player_type_specific_components.AdvancedChatComponent — DECLARES_METHOD → arena_components.player_type_specific_components.AdvancedChatComponent._handleServerLocationCommand (Runtime class dictionary)
- arena_components.player_type_specific_components.AdvancedChatComponent — DECLARES_METHOD → arena_components.player_type_specific_components.AdvancedChatComponent._handleTargetPointCommand (Runtime class dictionary)
- arena_components.player_type_specific_components.AdvancedChatComponent — DECLARES_METHOD → arena_components.player_type_specific_components.AdvancedChatComponent._handleVehicleCommand (Runtime class dictionary)
- arena_components.player_type_specific_components.AdvancedChatComponent — DECLARES_METHOD → arena_components.player_type_specific_components.AdvancedChatComponent._isAliveVehicle (Runtime class dictionary)
- arena_components.player_type_specific_components.AdvancedChatComponent — DECLARES_METHOD → arena_components.player_type_specific_components.AdvancedChatComponent._isLastPrebattleMarkerOwner (Runtime class dictionary)
- arena_components.player_type_specific_components.AdvancedChatComponent — DECLARES_METHOD → arena_components.player_type_specific_components.AdvancedChatComponent._isPrebattleWaypoint (Runtime class dictionary)
- arena_components.player_type_specific_components.AdvancedChatComponent — DECLARES_METHOD → arena_components.player_type_specific_components.AdvancedChatComponent._me_onBattleUserActionReceived (Runtime class dictionary)
- arena_components.player_type_specific_components.AdvancedChatComponent — DECLARES_METHOD → arena_components.player_type_specific_components.AdvancedChatComponent._notifyReplyCommandUpdate (Runtime class dictionary)
- arena_components.player_type_specific_components.AdvancedChatComponent — DECLARES_METHOD → arena_components.player_type_specific_components.AdvancedChatComponent._onArenaVehicleKilled (Runtime class dictionary)
- arena_components.player_type_specific_components.AdvancedChatComponent — DECLARES_METHOD → arena_components.player_type_specific_components.AdvancedChatComponent._onAvatarBecomeNonPlayer (Runtime class dictionary)
- arena_components.player_type_specific_components.AdvancedChatComponent — DECLARES_METHOD → arena_components.player_type_specific_components.AdvancedChatComponent._onAvatarBecomePlayer (Runtime class dictionary)
- arena_components.player_type_specific_components.AdvancedChatComponent — DECLARES_METHOD → arena_components.player_type_specific_components.AdvancedChatComponent._onAvatarReady (Runtime class dictionary)
- arena_components.player_type_specific_components.AdvancedChatComponent — DECLARES_METHOD → arena_components.player_type_specific_components.AdvancedChatComponent._onBattleCommunicationsSettingsChanged (Runtime class dictionary)
- arena_components.player_type_specific_components.AdvancedChatComponent — DECLARES_METHOD → arena_components.player_type_specific_components.AdvancedChatComponent._onCommandReceived (Runtime class dictionary)
- arena_components.player_type_specific_components.AdvancedChatComponent — DECLARES_METHOD → arena_components.player_type_specific_components.AdvancedChatComponent._onDestructibleEntityStateChanged (Runtime class dictionary)
- arena_components.player_type_specific_components.AdvancedChatComponent — DECLARES_METHOD → arena_components.player_type_specific_components.AdvancedChatComponent._onSectorBaseCaptured (Runtime class dictionary)
- arena_components.player_type_specific_components.AdvancedChatComponent — DECLARES_METHOD → arena_components.player_type_specific_components.AdvancedChatComponent._onServerCommandReceived (Runtime class dictionary)
- arena_components.player_type_specific_components.AdvancedChatComponent — DECLARES_METHOD → arena_components.player_type_specific_components.AdvancedChatComponent._onVehicleMarkerRemoved (Runtime class dictionary)
- arena_components.player_type_specific_components.AdvancedChatComponent — DECLARES_METHOD → arena_components.player_type_specific_components.AdvancedChatComponent._onVehicleStateUpdated (Runtime class dictionary)
- arena_components.player_type_specific_components.AdvancedChatComponent — DECLARES_METHOD → arena_components.player_type_specific_components.AdvancedChatComponent._removeActiveCommands (Runtime class dictionary)
- arena_components.player_type_specific_components.AdvancedChatComponent — DECLARES_METHOD → arena_components.player_type_specific_components.AdvancedChatComponent._removeActualTargetIfDestroyed (Runtime class dictionary)
- arena_components.player_type_specific_components.AdvancedChatComponent — DECLARES_METHOD → arena_components.player_type_specific_components.AdvancedChatComponent._removeCommandMarkerCB (Runtime class dictionary)
- arena_components.player_type_specific_components.AdvancedChatComponent — DECLARES_METHOD → arena_components.player_type_specific_components.AdvancedChatComponent._removeEpicBattleEventsListeners (Runtime class dictionary)
- arena_components.player_type_specific_components.AdvancedChatComponent — DECLARES_METHOD → arena_components.player_type_specific_components.AdvancedChatComponent._removeEventListenersAndClear (Runtime class dictionary)
- arena_components.player_type_specific_components.AdvancedChatComponent — DECLARES_METHOD → arena_components.player_type_specific_components.AdvancedChatComponent._removeReplyContributionFromPlayer (Runtime class dictionary)
- arena_components.player_type_specific_components.AdvancedChatComponent — DECLARES_METHOD → arena_components.player_type_specific_components.AdvancedChatComponent._setFocusedOnMarker (Runtime class dictionary)
- arena_components.player_type_specific_components.AdvancedChatComponent — DECLARES_METHOD → arena_components.player_type_specific_components.AdvancedChatComponent._setInFocusCB (Runtime class dictionary)
- arena_components.player_type_specific_components.AdvancedChatComponent — DECLARES_METHOD → arena_components.player_type_specific_components.AdvancedChatComponent._tryRemovalOfPreviousLocationCommands (Runtime class dictionary)
- arena_components.player_type_specific_components.AdvancedChatComponent — DECLARES_METHOD → arena_components.player_type_specific_components.AdvancedChatComponent._tryRemovingCommandFromMarker (Runtime class dictionary)
- arena_components.player_type_specific_components.AdvancedChatComponent — DECLARES_METHOD → arena_components.player_type_specific_components.AdvancedChatComponent.activate (Runtime class dictionary)
- arena_components.player_type_specific_components.AdvancedChatComponent — DECLARES_METHOD → arena_components.player_type_specific_components.AdvancedChatComponent.deactivate (Runtime class dictionary)
- arena_components.player_type_specific_components.AdvancedChatComponent — DECLARES_METHOD → arena_components.player_type_specific_components.AdvancedChatComponent.getCommandDataForTargetIDAndMarkerType (Runtime class dictionary)
- arena_components.player_type_specific_components.AdvancedChatComponent — DECLARES_METHOD → arena_components.player_type_specific_components.AdvancedChatComponent.getReplyStateForTargetIDAndMarkerType (Runtime class dictionary)
- arena_components.player_type_specific_components.AdvancedChatComponent — DECLARES_METHOD → arena_components.player_type_specific_components.AdvancedChatComponent.isTargetAllyCommittedToMe (Runtime class dictionary)
- arena_components.player_type_specific_components.AdvancedChatComponent — DECLARES_METHOD → arena_components.player_type_specific_components.AdvancedChatComponent.removeActualTargetIfDestroyed (Runtime class dictionary)
- arena_components.player_type_specific_components.AdvancedChatComponent — INHERITS → arena_component_system.client_arena_component_system.ClientArenaComponent (Runtime class __bases__)
- arena_components.player_type_specific_components.ArenaEquipmentComponent — DECLARES_METHOD → arena_components.player_type_specific_components.ArenaEquipmentComponent._ArenaEquipmentComponent__checkAffectComponent (Runtime class dictionary)
- arena_components.player_type_specific_components.ArenaEquipmentComponent — DECLARES_METHOD → arena_components.player_type_specific_components.ArenaEquipmentComponent._ArenaEquipmentComponent__doUpdateSmokePostEffect (Runtime class dictionary)
- arena_components.player_type_specific_components.ArenaEquipmentComponent — DECLARES_METHOD → arena_components.player_type_specific_components.ArenaEquipmentComponent._ArenaEquipmentComponent__evaluateEffectSourceData (Runtime class dictionary)
- arena_components.player_type_specific_components.ArenaEquipmentComponent — DECLARES_METHOD → arena_components.player_type_specific_components.ArenaEquipmentComponent._ArenaEquipmentComponent__evaluateExposedData (Runtime class dictionary)
- arena_components.player_type_specific_components.ArenaEquipmentComponent — DECLARES_METHOD → arena_components.player_type_specific_components.ArenaEquipmentComponent._ArenaEquipmentComponent__getMotor (Runtime class dictionary)
- arena_components.player_type_specific_components.ArenaEquipmentComponent — DECLARES_METHOD → arena_components.player_type_specific_components.ArenaEquipmentComponent._ArenaEquipmentComponent__onCameraChanged (Runtime class dictionary)
- arena_components.player_type_specific_components.ArenaEquipmentComponent — DECLARES_METHOD → arena_components.player_type_specific_components.ArenaEquipmentComponent._ArenaEquipmentComponent__onSmokeScreenUpdated (Runtime class dictionary)
- arena_components.player_type_specific_components.ArenaEquipmentComponent — DECLARES_METHOD → arena_components.player_type_specific_components.ArenaEquipmentComponent._ArenaEquipmentComponent__onVehicleStateUpdated (Runtime class dictionary)
- arena_components.player_type_specific_components.ArenaEquipmentComponent — DECLARES_METHOD → arena_components.player_type_specific_components.ArenaEquipmentComponent._ArenaEquipmentComponent__removeEffect (Runtime class dictionary)
- arena_components.player_type_specific_components.ArenaEquipmentComponent — DECLARES_METHOD → arena_components.player_type_specific_components.ArenaEquipmentComponent._ArenaEquipmentComponent__restartEffectData (Runtime class dictionary)
- arena_components.player_type_specific_components.ArenaEquipmentComponent — DECLARES_METHOD → arena_components.player_type_specific_components.ArenaEquipmentComponent._ArenaEquipmentComponent__subscribe (Runtime class dictionary)
- arena_components.player_type_specific_components.ArenaEquipmentComponent — DECLARES_METHOD → arena_components.player_type_specific_components.ArenaEquipmentComponent._ArenaEquipmentComponent__unsubscribe (Runtime class dictionary)
- arena_components.player_type_specific_components.ArenaEquipmentComponent — DECLARES_METHOD → arena_components.player_type_specific_components.ArenaEquipmentComponent._ArenaEquipmentComponent__updateExposedToEffect (Runtime class dictionary)
- arena_components.player_type_specific_components.ArenaEquipmentComponent — DECLARES_METHOD → arena_components.player_type_specific_components.ArenaEquipmentComponent._ArenaEquipmentComponent__updateSmokePostEffect (Runtime class dictionary)
- arena_components.player_type_specific_components.ArenaEquipmentComponent — DECLARES_METHOD → arena_components.player_type_specific_components.ArenaEquipmentComponent._updateEffectSource (Runtime class dictionary)
- arena_components.player_type_specific_components.ArenaEquipmentComponent — DECLARES_METHOD → arena_components.player_type_specific_components.ArenaEquipmentComponent.activate (Runtime class dictionary)
- arena_components.player_type_specific_components.ArenaEquipmentComponent — DECLARES_METHOD → arena_components.player_type_specific_components.ArenaEquipmentComponent.deactivate (Runtime class dictionary)
- arena_components.player_type_specific_components.ArenaEquipmentComponent — DECLARES_METHOD → arena_components.player_type_specific_components.ArenaEquipmentComponent.removeHealPoint (Runtime class dictionary)
- arena_components.player_type_specific_components.ArenaEquipmentComponent — DECLARES_METHOD → arena_components.player_type_specific_components.ArenaEquipmentComponent.removeInspire (Runtime class dictionary)
- arena_components.player_type_specific_components.ArenaEquipmentComponent — DECLARES_METHOD → arena_components.player_type_specific_components.ArenaEquipmentComponent.removeRepairPoint (Runtime class dictionary)
- arena_components.player_type_specific_components.ArenaEquipmentComponent — DECLARES_METHOD → arena_components.player_type_specific_components.ArenaEquipmentComponent.updateDebuff (Runtime class dictionary)
- arena_components.player_type_specific_components.ArenaEquipmentComponent — DECLARES_METHOD → arena_components.player_type_specific_components.ArenaEquipmentComponent.updateHealOverTime (Runtime class dictionary)
- arena_components.player_type_specific_components.ArenaEquipmentComponent — DECLARES_METHOD → arena_components.player_type_specific_components.ArenaEquipmentComponent.updateHealing (Runtime class dictionary)
- arena_components.player_type_specific_components.ArenaEquipmentComponent — DECLARES_METHOD → arena_components.player_type_specific_components.ArenaEquipmentComponent.updateHealingSource (Runtime class dictionary)
- arena_components.player_type_specific_components.ArenaEquipmentComponent — DECLARES_METHOD → arena_components.player_type_specific_components.ArenaEquipmentComponent.updateInspired (Runtime class dictionary)
- arena_components.player_type_specific_components.ArenaEquipmentComponent — DECLARES_METHOD → arena_components.player_type_specific_components.ArenaEquipmentComponent.updateInspiringSource (Runtime class dictionary)
- arena_components.player_type_specific_components.ArenaEquipmentComponent — INHERITS → arena_component_system.client_arena_component_system.ClientArenaComponent (Runtime class __bases__)
- arena_components.player_type_specific_components.ArenaEquipmentComponent — INHERITS → helpers.CallbackDelayer.CallbackDelayer (Runtime class __bases__)
- arena_components.player_type_specific_components.EpicBattlePlayerDataComponent — DECLARES_METHOD → arena_components.player_type_specific_components.EpicBattlePlayerDataComponent._EpicBattlePlayerDataComponent__getHQSectorID (Runtime class dictionary)
- arena_components.player_type_specific_components.EpicBattlePlayerDataComponent — DECLARES_METHOD → arena_components.player_type_specific_components.EpicBattlePlayerDataComponent._EpicBattlePlayerDataComponent__getPlayerLives (Runtime class dictionary)
- arena_components.player_type_specific_components.EpicBattlePlayerDataComponent — DECLARES_METHOD → arena_components.player_type_specific_components.EpicBattlePlayerDataComponent._EpicBattlePlayerDataComponent__getPlayerSectorID (Runtime class dictionary)
- arena_components.player_type_specific_components.EpicBattlePlayerDataComponent — DECLARES_METHOD → arena_components.player_type_specific_components.EpicBattlePlayerDataComponent._EpicBattlePlayerDataComponent__getRespawnLane (Runtime class dictionary)
- arena_components.player_type_specific_components.EpicBattlePlayerDataComponent — DECLARES_METHOD → arena_components.player_type_specific_components.EpicBattlePlayerDataComponent._EpicBattlePlayerDataComponent__onFrontlineCenterOfMassUpdated (Runtime class dictionary)
- arena_components.player_type_specific_components.EpicBattlePlayerDataComponent — DECLARES_METHOD → arena_components.player_type_specific_components.EpicBattlePlayerDataComponent._EpicBattlePlayerDataComponent__onLiveUpdateTimerUpdated (Runtime class dictionary)
- arena_components.player_type_specific_components.EpicBattlePlayerDataComponent — DECLARES_METHOD → arena_components.player_type_specific_components.EpicBattlePlayerDataComponent._EpicBattlePlayerDataComponent__onLivesPerTeamGroupUpdated (Runtime class dictionary)
- arena_components.player_type_specific_components.EpicBattlePlayerDataComponent — DECLARES_METHOD → arena_components.player_type_specific_components.EpicBattlePlayerDataComponent._EpicBattlePlayerDataComponent__onPlayerOutOfLivesAdded (Runtime class dictionary)
- arena_components.player_type_specific_components.EpicBattlePlayerDataComponent — DECLARES_METHOD → arena_components.player_type_specific_components.EpicBattlePlayerDataComponent._EpicBattlePlayerDataComponent__onPlayerOutOfLivesDeleted (Runtime class dictionary)
- arena_components.player_type_specific_components.EpicBattlePlayerDataComponent — DECLARES_METHOD → arena_components.player_type_specific_components.EpicBattlePlayerDataComponent._EpicBattlePlayerDataComponent__onRespawnOffsetsUpdated (Runtime class dictionary)
- arena_components.player_type_specific_components.EpicBattlePlayerDataComponent — DECLARES_METHOD → arena_components.player_type_specific_components.EpicBattlePlayerDataComponent._EpicBattlePlayerDataComponent__updatePlayerOutOfLives (Runtime class dictionary)
- arena_components.player_type_specific_components.EpicBattlePlayerDataComponent — DECLARES_METHOD → arena_components.player_type_specific_components.EpicBattlePlayerDataComponent._EpicBattlePlayerDataComponent__vehiclePlayerSectorUpdated (Runtime class dictionary)
- arena_components.player_type_specific_components.EpicBattlePlayerDataComponent — DECLARES_METHOD → arena_components.player_type_specific_components.EpicBattlePlayerDataComponent._vehiclePlayerGroupsUpdated (Runtime class dictionary)
- arena_components.player_type_specific_components.EpicBattlePlayerDataComponent — DECLARES_METHOD → arena_components.player_type_specific_components.EpicBattlePlayerDataComponent.activate (Runtime class dictionary)
- arena_components.player_type_specific_components.EpicBattlePlayerDataComponent — DECLARES_METHOD → arena_components.player_type_specific_components.EpicBattlePlayerDataComponent.deactivate (Runtime class dictionary)
- arena_components.player_type_specific_components.EpicBattlePlayerDataComponent — DECLARES_METHOD → arena_components.player_type_specific_components.EpicBattlePlayerDataComponent.getFrontlineCenters (Runtime class dictionary)
- arena_components.player_type_specific_components.EpicBattlePlayerDataComponent — DECLARES_METHOD → arena_components.player_type_specific_components.EpicBattlePlayerDataComponent.getGameTimeToAddPerCapture (Runtime class dictionary)
- arena_components.player_type_specific_components.EpicBattlePlayerDataComponent — DECLARES_METHOD → arena_components.player_type_specific_components.EpicBattlePlayerDataComponent.getGameTimeToAddWhenAllCaptured (Runtime class dictionary)
- arena_components.player_type_specific_components.EpicBattlePlayerDataComponent — DECLARES_METHOD → arena_components.player_type_specific_components.EpicBattlePlayerDataComponent.getPhysicalLaneForVehicle (Runtime class dictionary)
- arena_components.player_type_specific_components.EpicBattlePlayerDataComponent — DECLARES_METHOD → arena_components.player_type_specific_components.EpicBattlePlayerDataComponent.getPhysicalSectorForAllVehicles (Runtime class dictionary)
- arena_components.player_type_specific_components.EpicBattlePlayerDataComponent — DECLARES_METHOD → arena_components.player_type_specific_components.EpicBattlePlayerDataComponent.getPhysicalSectorForVehicle (Runtime class dictionary)
- arena_components.player_type_specific_components.EpicBattlePlayerDataComponent — DECLARES_METHOD → arena_components.player_type_specific_components.EpicBattlePlayerDataComponent.getPlayerGroupForPlayer (Runtime class dictionary)
- arena_components.player_type_specific_components.EpicBattlePlayerDataComponent — DECLARES_METHOD → arena_components.player_type_specific_components.EpicBattlePlayerDataComponent.getPlayerGroupForVehicle (Runtime class dictionary)
- arena_components.player_type_specific_components.EpicBattlePlayerDataComponent — DECLARES_METHOD → arena_components.player_type_specific_components.EpicBattlePlayerDataComponent.getPlayerInHQSector (Runtime class dictionary)
- arena_components.player_type_specific_components.EpicBattlePlayerDataComponent — DECLARES_METHOD → arena_components.player_type_specific_components.EpicBattlePlayerDataComponent.getPlayerLivesForTeam (Runtime class dictionary)
- arena_components.player_type_specific_components.EpicBattlePlayerDataComponent — DECLARES_METHOD → arena_components.player_type_specific_components.EpicBattlePlayerDataComponent.getPlayerLivesForTeamAndGroup (Runtime class dictionary)
- arena_components.player_type_specific_components.EpicBattlePlayerDataComponent — DECLARES_METHOD → arena_components.player_type_specific_components.EpicBattlePlayerDataComponent.getPlayersForTeamAndGroup (Runtime class dictionary)
- arena_components.player_type_specific_components.EpicBattlePlayerDataComponent — DECLARES_METHOD → arena_components.player_type_specific_components.EpicBattlePlayerDataComponent.getRespawnOffsetsForTeam (Runtime class dictionary)
- arena_components.player_type_specific_components.EpicBattlePlayerDataComponent — DECLARES_METHOD → arena_components.player_type_specific_components.EpicBattlePlayerDataComponent.setPhysicalLane (Runtime class dictionary)
- arena_components.player_type_specific_components.EpicBattlePlayerDataComponent — DECLARES_METHOD → arena_components.player_type_specific_components.EpicBattlePlayerDataComponent.setPlayerLaneByPlayerGroups (Runtime class dictionary)
- arena_components.player_type_specific_components.EpicBattlePlayerDataComponent — DECLARES_METHOD → arena_components.player_type_specific_components.EpicBattlePlayerDataComponent.setPlayerXP (Runtime class dictionary)
- arena_components.player_type_specific_components.EpicBattlePlayerDataComponent — DECLARES_METHOD → arena_components.player_type_specific_components.EpicBattlePlayerDataComponent.setPurchasedAbilities (Runtime class dictionary)
- arena_components.player_type_specific_components.EpicBattlePlayerDataComponent — DECLARES_PROPERTY → arena_components.player_type_specific_components.EpicBattlePlayerDataComponent.hqSectorID (Runtime property descriptor)
- arena_components.player_type_specific_components.EpicBattlePlayerDataComponent — DECLARES_PROPERTY → arena_components.player_type_specific_components.EpicBattlePlayerDataComponent.physicalLane (Runtime property descriptor)
- arena_components.player_type_specific_components.EpicBattlePlayerDataComponent — DECLARES_PROPERTY → arena_components.player_type_specific_components.EpicBattlePlayerDataComponent.physicalSectorGroup (Runtime property descriptor)
- arena_components.player_type_specific_components.EpicBattlePlayerDataComponent — DECLARES_PROPERTY → arena_components.player_type_specific_components.EpicBattlePlayerDataComponent.playerLives (Runtime property descriptor)
- arena_components.player_type_specific_components.EpicBattlePlayerDataComponent — DECLARES_PROPERTY → arena_components.player_type_specific_components.EpicBattlePlayerDataComponent.playerSectorID (Runtime property descriptor)
- arena_components.player_type_specific_components.EpicBattlePlayerDataComponent — DECLARES_PROPERTY → arena_components.player_type_specific_components.EpicBattlePlayerDataComponent.playerXP (Runtime property descriptor)
- arena_components.player_type_specific_components.EpicBattlePlayerDataComponent — DECLARES_PROPERTY → arena_components.player_type_specific_components.EpicBattlePlayerDataComponent.reinforcementTimer (Runtime property descriptor)
- arena_components.player_type_specific_components.EpicBattlePlayerDataComponent — DECLARES_PROPERTY → arena_components.player_type_specific_components.EpicBattlePlayerDataComponent.respawnLane (Runtime property descriptor)
- arena_components.player_type_specific_components.EpicBattlePlayerDataComponent — INHERITS → arena_components.player_data_component.PlayerDataComponent (Runtime class __bases__)
- arena_components.player_type_specific_components.EpicSectorWarningComponent — DECLARES_METHOD → arena_components.player_type_specific_components.EpicSectorWarningComponent._EpicSectorWarningComponent__calcEdgeLine (Runtime class dictionary)
- arena_components.player_type_specific_components.EpicSectorWarningComponent — DECLARES_METHOD → arena_components.player_type_specific_components.EpicSectorWarningComponent._EpicSectorWarningComponent__getNodeGeometry (Runtime class dictionary)
- arena_components.player_type_specific_components.EpicSectorWarningComponent — DECLARES_METHOD → arena_components.player_type_specific_components.EpicSectorWarningComponent._EpicSectorWarningComponent__onAvatarReady (Runtime class dictionary)
- arena_components.player_type_specific_components.EpicSectorWarningComponent — DECLARES_METHOD → arena_components.player_type_specific_components.EpicSectorWarningComponent._EpicSectorWarningComponent__onPlayerInProtectionZone (Runtime class dictionary)
- arena_components.player_type_specific_components.EpicSectorWarningComponent — DECLARES_METHOD → arena_components.player_type_specific_components.EpicSectorWarningComponent._EpicSectorWarningComponent__onPlayerSectorGroupChanged (Runtime class dictionary)
- arena_components.player_type_specific_components.EpicSectorWarningComponent — DECLARES_METHOD → arena_components.player_type_specific_components.EpicSectorWarningComponent._EpicSectorWarningComponent__onProtectionZoneActive (Runtime class dictionary)
- arena_components.player_type_specific_components.EpicSectorWarningComponent — DECLARES_METHOD → arena_components.player_type_specific_components.EpicSectorWarningComponent._EpicSectorWarningComponent__onProtectionZoneAdded (Runtime class dictionary)
- arena_components.player_type_specific_components.EpicSectorWarningComponent — DECLARES_METHOD → arena_components.player_type_specific_components.EpicSectorWarningComponent._EpicSectorWarningComponent__onSectorAdded (Runtime class dictionary)
- arena_components.player_type_specific_components.EpicSectorWarningComponent — DECLARES_METHOD → arena_components.player_type_specific_components.EpicSectorWarningComponent._EpicSectorWarningComponent__onSectorGroupTransitionTimeChanged (Runtime class dictionary)
- arena_components.player_type_specific_components.EpicSectorWarningComponent — DECLARES_METHOD → arena_components.player_type_specific_components.EpicSectorWarningComponent._EpicSectorWarningComponent__onSectorGroupUpdated (Runtime class dictionary)
- arena_components.player_type_specific_components.EpicSectorWarningComponent — DECLARES_METHOD → arena_components.player_type_specific_components.EpicSectorWarningComponent._EpicSectorWarningComponent__showEdgeState (Runtime class dictionary)
- arena_components.player_type_specific_components.EpicSectorWarningComponent — DECLARES_METHOD → arena_components.player_type_specific_components.EpicSectorWarningComponent._EpicSectorWarningComponent__showWarning (Runtime class dictionary)
- arena_components.player_type_specific_components.EpicSectorWarningComponent — DECLARES_METHOD → arena_components.player_type_specific_components.EpicSectorWarningComponent._EpicSectorWarningComponent__startCountdownTimer (Runtime class dictionary)
- arena_components.player_type_specific_components.EpicSectorWarningComponent — DECLARES_METHOD → arena_components.player_type_specific_components.EpicSectorWarningComponent._EpicSectorWarningComponent__tick (Runtime class dictionary)
- arena_components.player_type_specific_components.EpicSectorWarningComponent — DECLARES_METHOD → arena_components.player_type_specific_components.EpicSectorWarningComponent._EpicSectorWarningComponent__updateProtectionZone (Runtime class dictionary)
- arena_components.player_type_specific_components.EpicSectorWarningComponent — DECLARES_METHOD → arena_components.player_type_specific_components.EpicSectorWarningComponent.activate (Runtime class dictionary)
- arena_components.player_type_specific_components.EpicSectorWarningComponent — DECLARES_METHOD → arena_components.player_type_specific_components.EpicSectorWarningComponent.deactivate (Runtime class dictionary)
- arena_components.player_type_specific_components.EpicSectorWarningComponent — DECLARES_METHOD → arena_components.player_type_specific_components.EpicSectorWarningComponent.destroy (Runtime class dictionary)
- arena_components.player_type_specific_components.EpicSectorWarningComponent — DECLARES_METHOD → arena_components.player_type_specific_components.EpicSectorWarningComponent.getEdgeByID (Runtime class dictionary)
- arena_components.player_type_specific_components.EpicSectorWarningComponent — DECLARES_METHOD → arena_components.player_type_specific_components.EpicSectorWarningComponent.getEdgeIdsByNodeId (Runtime class dictionary)
- arena_components.player_type_specific_components.EpicSectorWarningComponent — DECLARES_PROPERTY → arena_components.player_type_specific_components.EpicSectorWarningComponent.edges (Runtime property descriptor)
- arena_components.player_type_specific_components.EpicSectorWarningComponent — DECLARES_PROPERTY → arena_components.player_type_specific_components.EpicSectorWarningComponent.protectionZones (Runtime property descriptor)
- arena_components.player_type_specific_components.EpicSectorWarningComponent — DECLARES_PROPERTY → arena_components.player_type_specific_components.EpicSectorWarningComponent.warnings (Runtime property descriptor)
- arena_components.player_type_specific_components.EpicSectorWarningComponent — INHERITS → arena_component_system.client_arena_component_system.ClientArenaComponent (Runtime class __bases__)
- arena_components.player_type_specific_components.EpicSectorWarningComponent — INHERITS → helpers.CallbackDelayer.CallbackDelayer (Runtime class __bases__)
- arena_components.player_type_specific_components.OvertimeComponent — DECLARES_METHOD → arena_components.player_type_specific_components.OvertimeComponent._OvertimeComponent__endOvertime (Runtime class dictionary)
- arena_components.player_type_specific_components.OvertimeComponent — DECLARES_METHOD → arena_components.player_type_specific_components.OvertimeComponent._OvertimeComponent__onDataChanged (Runtime class dictionary)
- arena_components.player_type_specific_components.OvertimeComponent — DECLARES_METHOD → arena_components.player_type_specific_components.OvertimeComponent._OvertimeComponent__onDurationUpdated (Runtime class dictionary)
- arena_components.player_type_specific_components.OvertimeComponent — DECLARES_METHOD → arena_components.player_type_specific_components.OvertimeComponent._OvertimeComponent__onEndTimeUpdated (Runtime class dictionary)
- arena_components.player_type_specific_components.OvertimeComponent — DECLARES_METHOD → arena_components.player_type_specific_components.OvertimeComponent._OvertimeComponent__startOvertime (Runtime class dictionary)
- arena_components.player_type_specific_components.OvertimeComponent — DECLARES_METHOD → arena_components.player_type_specific_components.OvertimeComponent.activate (Runtime class dictionary)
- arena_components.player_type_specific_components.OvertimeComponent — DECLARES_METHOD → arena_components.player_type_specific_components.OvertimeComponent.deactivate (Runtime class dictionary)
- arena_components.player_type_specific_components.OvertimeComponent — DECLARES_METHOD → arena_components.player_type_specific_components.OvertimeComponent.destroy (Runtime class dictionary)
- arena_components.player_type_specific_components.OvertimeComponent — DECLARES_PROPERTY → arena_components.player_type_specific_components.OvertimeComponent.duration (Runtime property descriptor)
- arena_components.player_type_specific_components.OvertimeComponent — DECLARES_PROPERTY → arena_components.player_type_specific_components.OvertimeComponent.endTime (Runtime property descriptor)
- arena_components.player_type_specific_components.OvertimeComponent — DECLARES_PROPERTY → arena_components.player_type_specific_components.OvertimeComponent.isActive (Runtime property descriptor)
- arena_components.player_type_specific_components.OvertimeComponent — INHERITS → arena_component_system.client_arena_component_system.ClientArenaComponent (Runtime class __bases__)
- arena_components.player_type_specific_components.OvertimeComponent — INHERITS → helpers.CallbackDelayer.CallbackDelayer (Runtime class __bases__)
- arena_components.player_type_specific_components.PlayerDataComponent — DECLARES_METHOD → arena_components.player_type_specific_components.PlayerDataComponent._PlayerDataComponent__getPlayerGroups (Runtime class dictionary)
- arena_components.player_type_specific_components.PlayerDataComponent — DECLARES_METHOD → arena_components.player_type_specific_components.PlayerDataComponent._PlayerDataComponent__getPlayerRank (Runtime class dictionary)
- arena_components.player_type_specific_components.PlayerDataComponent — DECLARES_METHOD → arena_components.player_type_specific_components.PlayerDataComponent._PlayerDataComponent__onTeamRanksUpdated (Runtime class dictionary)
- arena_components.player_type_specific_components.PlayerDataComponent — DECLARES_METHOD → arena_components.player_type_specific_components.PlayerDataComponent._vehiclePlayerGroupsUpdated (Runtime class dictionary)
- arena_components.player_type_specific_components.PlayerDataComponent — DECLARES_METHOD → arena_components.player_type_specific_components.PlayerDataComponent.activate (Runtime class dictionary)
- arena_components.player_type_specific_components.PlayerDataComponent — DECLARES_METHOD → arena_components.player_type_specific_components.PlayerDataComponent.deactivate (Runtime class dictionary)
- arena_components.player_type_specific_components.PlayerDataComponent — DECLARES_METHOD → arena_components.player_type_specific_components.PlayerDataComponent.getPlayerGroupForPlayer (Runtime class dictionary)
- arena_components.player_type_specific_components.PlayerDataComponent — DECLARES_METHOD → arena_components.player_type_specific_components.PlayerDataComponent.getPlayerGroupForVehicle (Runtime class dictionary)
- arena_components.player_type_specific_components.PlayerDataComponent — DECLARES_METHOD → arena_components.player_type_specific_components.PlayerDataComponent.getTresholdForRanks (Runtime class dictionary)
- arena_components.player_type_specific_components.PlayerDataComponent — DECLARES_METHOD → arena_components.player_type_specific_components.PlayerDataComponent.playerIngameRanksEnabled (Runtime class dictionary)
- arena_components.player_type_specific_components.PlayerDataComponent — DECLARES_PROPERTY → arena_components.player_type_specific_components.PlayerDataComponent.playerGroups (Runtime property descriptor)
- arena_components.player_type_specific_components.PlayerDataComponent — DECLARES_PROPERTY → arena_components.player_type_specific_components.PlayerDataComponent.playerGroupsEnabled (Runtime property descriptor)
- arena_components.player_type_specific_components.PlayerDataComponent — DECLARES_PROPERTY → arena_components.player_type_specific_components.PlayerDataComponent.playerRank (Runtime property descriptor)
- arena_components.player_type_specific_components.PlayerDataComponent — INHERITS → arena_component_system.client_arena_component_system.ClientArenaComponent (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-17T11:47:29Z | runtime_introspection | Read-only REPL inventory: 178 symbols and 176 relationships.
