# last_stand.gui.scaleform.daapi.view.battle.game_messages_panel runtime API

- Module: last_stand.gui.scaleform.daapi.view.battle.game_messages_panel
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:33:27Z
- Symbols: 18
- Resources: 0

## Runtime symbols

### last_stand.gui.scaleform.daapi.view.battle.game_messages_panel

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 16, 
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
  "attribute_count": 38, 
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
  "attribute_count": 13, 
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
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.game_messages_panel.GameMessagesPanel"
}

### last_stand.gui.scaleform.daapi.view.battle.game_messages_panel.GameMessagesPanel._dispose

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.game_messages_panel.GameMessagesPanel"
}

### last_stand.gui.scaleform.daapi.view.battle.game_messages_panel.GameMessagesPanel._getMessageType

- Kind: method
- Signature: (self, winningTeam)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.game_messages_panel.GameMessagesPanel"
}

### last_stand.gui.scaleform.daapi.view.battle.game_messages_panel.GameMessagesPanel._populate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.game_messages_panel.GameMessagesPanel"
}

### last_stand.gui.scaleform.daapi.view.battle.game_messages_panel.GameMessagesPanel._sendEndGameMessage

- Kind: method
- Signature: (self, messageType, subTitle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.game_messages_panel.GameMessagesPanel"
}

### last_stand.gui.scaleform.daapi.view.battle.game_messages_panel.GameMessagesPanel.onMessageEnded

- Kind: method
- Signature: (self, msgType, msgID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.game_messages_panel.GameMessagesPanel"
}

### last_stand.gui.scaleform.daapi.view.battle.game_messages_panel.GameMessagesPanel.onMessageHiding

- Kind: method
- Signature: (self, msgType, msgID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.game_messages_panel.GameMessagesPanel"
}

### last_stand.gui.scaleform.daapi.view.battle.game_messages_panel.GameMessagesPanel.onMessagePhaseStarted

- Kind: method
- Signature: (self, type, modificator, id)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.game_messages_panel.GameMessagesPanel"
}

### last_stand.gui.scaleform.daapi.view.battle.game_messages_panel.GameMessagesPanel.onMessageStarted

- Kind: method
- Signature: (self, msgType, modificator, msgID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.game_messages_panel.GameMessagesPanel"
}

### last_stand.gui.scaleform.daapi.view.battle.game_messages_panel.GameMessagesPanel.sendEndGameMessage

- Kind: method
- Signature: (self, winningTeam, reason)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.game_messages_panel.GameMessagesPanel"
}

### last_stand.gui.scaleform.daapi.view.battle.game_messages_panel.GameMessagesPanel.setFlashObject

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.game_messages_panel.GameMessagesPanel"
}

### last_stand.gui.scaleform.daapi.view.battle.game_messages_panel.LSGameMessagesPanel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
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
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.game_messages_panel.LSGameMessagesPanel"
}

### last_stand.gui.scaleform.daapi.view.battle.game_messages_panel.PlayerMessageData

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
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
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.game_messages_panel.PlayerMessageData"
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

- 2026-12-13T12:33:27Z | runtime_introspection | Read-only REPL inventory: 18 symbols and 20 relationships.
