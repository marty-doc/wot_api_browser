# last_stand.gui.scaleform.daapi.view.battle.game_messages_panel runtime API

- Module: last_stand.gui.scaleform.daapi.view.battle.game_messages_panel
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T13:01:42Z
- Symbols: 18
- Resources: 0

## Runtime symbols

### last_stand.gui.scaleform.daapi.view.battle.game_messages_panel

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "ARENA_BONUS_TYPE_IDS", 
    "BigWorld", 
    "GAME_MESSAGES_CONSTS", 
    "GameMessagesPanel", 
    "LSGameMessagesPanel", 
    "PlayerMessageData", 
    "R", 
    "absolute_import", 
    "avatar_getter", 
    "backport"
  ]
}

### last_stand.gui.scaleform.daapi.view.battle.game_messages_panel.GAME_MESSAGES_CONSTS

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 34, 
  "attribute_names": [
    "BASE_CAPTURED", 
    "BASE_CAPTURED_POSITIVE", 
    "BASE_CONTESTED", 
    "BASE_CONTESTED_POSITIVE", 
    "CAPTURE_BASE", 
    "DEFAULT_MESSAGE_LENGTH", 
    "DEFEAT", 
    "DEFEND_BASE", 
    "DEFEND_OBJECTIVE", 
    "DESTROY_OBJECTIVE", 
    "DRAW", 
    "GAME_MESSAGE_PRIORITY_DEFAULT", 
    "GAME_MESSAGE_PRIORITY_END_GAME", 
    "GAME_MESSAGE_PRIORITY_HIGH", 
    "GAME_MESSAGE_PRIORITY_LOW", 
    "GENERAL_RANK_REACHED", 
    "HQ_BATTLE_STARTED", 
    "HQ_BATTLE_STARTED_POSITIVE", 
    "OBJECTIVE_DESTROYED", 
    "OBJECTIVE_DESTROYED_POSITIVE", 
    "OBJECTIVE_UNDER_ATTACK", 
    "OBJECTIVE_UNDER_ATTACK_POSITIVE", 
    "OVERTIME", 
    "RANK_UP", 
    "RETREAT", 
    "RETREAT_SUCCESSFUL", 
    "TIME_REMAINING", 
    "TIME_REMAINING_POSITIVE", 
    "UNLOCK_TANK_LEVEL", 
    "WIN", 
    "WITH_ADD_TIME", 
    "WITH_EVENT", 
    "WITH_HIDE", 
    "WITH_UNLOCK"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### last_stand.gui.scaleform.daapi.view.battle.game_messages_panel.GameMessagesPanel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "_addMessage", 
    "_dispose", 
    "_getMessageType", 
    "_populate", 
    "_sendEndGameMessage", 
    "onMessageEnded", 
    "onMessageHiding", 
    "onMessagePhaseStarted", 
    "onMessageStarted", 
    "sendEndGameMessage", 
    "setFlashObject"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.meta.GameMessagesPanelMeta.GameMessagesPanelMeta"
  ]
}

### last_stand.gui.scaleform.daapi.view.battle.game_messages_panel.GameMessagesPanel._addMessage

- Kind: method
- Signature: (self, msg)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.game_messages_panel.GameMessagesPanel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "msg"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/game_messages_panel.py", 
    "first_line": 33, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.battle.game_messages_panel.GameMessagesPanel._dispose

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.game_messages_panel.GameMessagesPanel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/game_messages_panel.py", 
    "first_line": 27, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.battle.game_messages_panel.GameMessagesPanel._getMessageType

- Kind: method
- Signature: (self, winningTeam)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.game_messages_panel.GameMessagesPanel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "winningTeam"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/game_messages_panel.py", 
    "first_line": 78, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.battle.game_messages_panel.GameMessagesPanel._populate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.game_messages_panel.GameMessagesPanel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/game_messages_panel.py", 
    "first_line": 22, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.battle.game_messages_panel.GameMessagesPanel._sendEndGameMessage

- Kind: method
- Signature: (self, messageType, subTitle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.game_messages_panel.GameMessagesPanel", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "messageType", 
      "subTitle"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/game_messages_panel.py", 
    "first_line": 61, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.battle.game_messages_panel.GameMessagesPanel.onMessageEnded

- Kind: method
- Signature: (self, msgType, msgID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.game_messages_panel.GameMessagesPanel", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "msgType", 
      "msgID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/game_messages_panel.py", 
    "first_line": 46, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.battle.game_messages_panel.GameMessagesPanel.onMessageHiding

- Kind: method
- Signature: (self, msgType, msgID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.game_messages_panel.GameMessagesPanel", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "msgType", 
      "msgID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/game_messages_panel.py", 
    "first_line": 51, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.battle.game_messages_panel.GameMessagesPanel.onMessagePhaseStarted

- Kind: method
- Signature: (self, type, modificator, id)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.game_messages_panel.GameMessagesPanel", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "type", 
      "modificator", 
      "id"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/game_messages_panel.py", 
    "first_line": 41, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.battle.game_messages_panel.GameMessagesPanel.onMessageStarted

- Kind: method
- Signature: (self, msgType, modificator, msgID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.game_messages_panel.GameMessagesPanel", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "msgType", 
      "modificator", 
      "msgID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/game_messages_panel.py", 
    "first_line": 36, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.battle.game_messages_panel.GameMessagesPanel.sendEndGameMessage

- Kind: method
- Signature: (self, winningTeam, reason)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.game_messages_panel.GameMessagesPanel", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "winningTeam", 
      "reason"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/game_messages_panel.py", 
    "first_line": 56, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.battle.game_messages_panel.GameMessagesPanel.setFlashObject

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.game_messages_panel.GameMessagesPanel", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "movieClip", 
      "autoPopulate", 
      "setScript"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "True", 
      "True"
    ], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/game_messages_panel.py", 
    "first_line": 89, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.battle.game_messages_panel.LSGameMessagesPanel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "sendEndGameMessage"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.game_messages_panel.GameMessagesPanel"
  ]
}

### last_stand.gui.scaleform.daapi.view.battle.game_messages_panel.LSGameMessagesPanel.sendEndGameMessage

- Kind: method
- Signature: (self, winningTeam, reason)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.game_messages_panel.LSGameMessagesPanel", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "winningTeam", 
      "reason"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/scaleform/daapi/view/battle/game_messages_panel.py", 
    "first_line": 13, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.battle.game_messages_panel.PlayerMessageData

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "getDict"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.game_messages_panel.playerMessageData"
  ]
}

### last_stand.gui.scaleform.daapi.view.battle.game_messages_panel.PlayerMessageData.getDict

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.game_messages_panel.PlayerMessageData", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/game_messages_panel.py", 
    "first_line": 17, 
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

- last_stand.gui.scaleform.daapi.view.battle.game_messages_panel.GAME_MESSAGES_CONSTS — INHERITS → __builtin__.object (Runtime class __bases__)
- last_stand.gui.scaleform.daapi.view.battle.game_messages_panel.GameMessagesPanel — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.game_messages_panel.GameMessagesPanel._addMessage (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.game_messages_panel.GameMessagesPanel — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.game_messages_panel.GameMessagesPanel._dispose (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.game_messages_panel.GameMessagesPanel — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.game_messages_panel.GameMessagesPanel._getMessageType (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.game_messages_panel.GameMessagesPanel — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.game_messages_panel.GameMessagesPanel._populate (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.game_messages_panel.GameMessagesPanel — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.game_messages_panel.GameMessagesPanel._sendEndGameMessage (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.game_messages_panel.GameMessagesPanel — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.game_messages_panel.GameMessagesPanel.onMessageEnded (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.game_messages_panel.GameMessagesPanel — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.game_messages_panel.GameMessagesPanel.onMessageHiding (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.game_messages_panel.GameMessagesPanel — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.game_messages_panel.GameMessagesPanel.onMessagePhaseStarted (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.game_messages_panel.GameMessagesPanel — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.game_messages_panel.GameMessagesPanel.onMessageStarted (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.game_messages_panel.GameMessagesPanel — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.game_messages_panel.GameMessagesPanel.sendEndGameMessage (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.game_messages_panel.GameMessagesPanel — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.game_messages_panel.GameMessagesPanel.setFlashObject (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.game_messages_panel.GameMessagesPanel — INHERITS → gui.Scaleform.daapi.view.meta.GameMessagesPanelMeta.GameMessagesPanelMeta (Runtime class __bases__)
- last_stand.gui.scaleform.daapi.view.battle.game_messages_panel.LSGameMessagesPanel — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.game_messages_panel.LSGameMessagesPanel.sendEndGameMessage (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.game_messages_panel.LSGameMessagesPanel — INHERITS → gui.Scaleform.daapi.view.battle.shared.game_messages_panel.GameMessagesPanel (Runtime class __bases__)
- last_stand.gui.scaleform.daapi.view.battle.game_messages_panel.PlayerMessageData — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.game_messages_panel.PlayerMessageData.getDict (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.game_messages_panel.PlayerMessageData — INHERITS → gui.Scaleform.daapi.view.battle.shared.game_messages_panel.playerMessageData (Runtime class __bases__)
- last_stand.gui.scaleform.daapi.view.battle.game_messages_panel — IMPORTS → BigWorld (Runtime module namespace reference)
- last_stand.gui.scaleform.daapi.view.battle.game_messages_panel — IMPORTS → gui.battle_control.avatar_getter (Runtime module namespace reference)
- last_stand.gui.scaleform.daapi.view.battle.game_messages_panel — IMPORTS → gui.impl.backport (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T13:01:42Z | runtime_introspection | Read-only REPL inventory: 18 symbols and 20 relationships.
