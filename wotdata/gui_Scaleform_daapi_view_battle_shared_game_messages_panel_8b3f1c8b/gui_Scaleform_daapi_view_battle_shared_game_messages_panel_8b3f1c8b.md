# gui.Scaleform.daapi.view.battle.shared.game_messages_panel runtime API

- Module: gui.Scaleform.daapi.view.battle.shared.game_messages_panel
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:26:20Z
- Symbols: 26
- Resources: 0

## Runtime symbols

### gui.Scaleform.daapi.view.battle.shared.game_messages_panel

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 18, 
  "attribute_names": [
    "BattleReplay", 
    "GAME_MESSAGES_CONSTS", 
    "GameMessagesPanel", 
    "GameMessagesPanelMeta", 
    "PlayerMessageData", 
    "R", 
    "absolute_import", 
    "avatar_getter", 
    "backport", 
    "makeRegularFinishResultLabel", 
    "namedtuple", 
    "toUpper"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.game_messages_panel.GAME_MESSAGES_CONSTS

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

### gui.Scaleform.daapi.view.battle.shared.game_messages_panel.GameMessagesPanel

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

### gui.Scaleform.daapi.view.battle.shared.game_messages_panel.GameMessagesPanel._addMessage

- Kind: method
- Signature: (self, msg)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.game_messages_panel.GameMessagesPanel"
}

### gui.Scaleform.daapi.view.battle.shared.game_messages_panel.GameMessagesPanel._dispose

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.game_messages_panel.GameMessagesPanel"
}

### gui.Scaleform.daapi.view.battle.shared.game_messages_panel.GameMessagesPanel._getMessageType

- Kind: method
- Signature: (self, winningTeam)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.game_messages_panel.GameMessagesPanel"
}

### gui.Scaleform.daapi.view.battle.shared.game_messages_panel.GameMessagesPanel._populate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.game_messages_panel.GameMessagesPanel"
}

### gui.Scaleform.daapi.view.battle.shared.game_messages_panel.GameMessagesPanel._sendEndGameMessage

- Kind: method
- Signature: (self, messageType, subTitle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.game_messages_panel.GameMessagesPanel"
}

### gui.Scaleform.daapi.view.battle.shared.game_messages_panel.GameMessagesPanel.onMessageEnded

- Kind: method
- Signature: (self, msgType, msgID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.game_messages_panel.GameMessagesPanel"
}

### gui.Scaleform.daapi.view.battle.shared.game_messages_panel.GameMessagesPanel.onMessageHiding

- Kind: method
- Signature: (self, msgType, msgID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.game_messages_panel.GameMessagesPanel"
}

### gui.Scaleform.daapi.view.battle.shared.game_messages_panel.GameMessagesPanel.onMessagePhaseStarted

- Kind: method
- Signature: (self, type, modificator, id)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.game_messages_panel.GameMessagesPanel"
}

### gui.Scaleform.daapi.view.battle.shared.game_messages_panel.GameMessagesPanel.onMessageStarted

- Kind: method
- Signature: (self, msgType, modificator, msgID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.game_messages_panel.GameMessagesPanel"
}

### gui.Scaleform.daapi.view.battle.shared.game_messages_panel.GameMessagesPanel.sendEndGameMessage

- Kind: method
- Signature: (self, winningTeam, reason)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.game_messages_panel.GameMessagesPanel"
}

### gui.Scaleform.daapi.view.battle.shared.game_messages_panel.GameMessagesPanel.setFlashObject

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.game_messages_panel.GameMessagesPanel"
}

### gui.Scaleform.daapi.view.battle.shared.game_messages_panel.GameMessagesPanelMeta

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "as_addMessageS", 
    "as_clearMessagesS", 
    "onMessageEnded", 
    "onMessageHiding", 
    "onMessagePhaseStarted", 
    "onMessageStarted"
  ], 
  "bases": [
    "gui.Scaleform.framework.entities.BaseDAAPIComponent.BaseDAAPIComponent"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.game_messages_panel.GameMessagesPanelMeta.as_addMessageS

- Kind: method
- Signature: (self, messageVO)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.game_messages_panel.GameMessagesPanelMeta"
}

### gui.Scaleform.daapi.view.battle.shared.game_messages_panel.GameMessagesPanelMeta.as_clearMessagesS

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.game_messages_panel.GameMessagesPanelMeta"
}

### gui.Scaleform.daapi.view.battle.shared.game_messages_panel.GameMessagesPanelMeta.onMessageEnded

- Kind: method
- Signature: (self, type, id)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.game_messages_panel.GameMessagesPanelMeta"
}

### gui.Scaleform.daapi.view.battle.shared.game_messages_panel.GameMessagesPanelMeta.onMessageHiding

- Kind: method
- Signature: (self, type, id)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.game_messages_panel.GameMessagesPanelMeta"
}

### gui.Scaleform.daapi.view.battle.shared.game_messages_panel.GameMessagesPanelMeta.onMessagePhaseStarted

- Kind: method
- Signature: (self, type, modificator, id)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.game_messages_panel.GameMessagesPanelMeta"
}

### gui.Scaleform.daapi.view.battle.shared.game_messages_panel.GameMessagesPanelMeta.onMessageStarted

- Kind: method
- Signature: (self, type, modificator, id)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.game_messages_panel.GameMessagesPanelMeta"
}

### gui.Scaleform.daapi.view.battle.shared.game_messages_panel.PlayerMessageData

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

### gui.Scaleform.daapi.view.battle.shared.game_messages_panel.PlayerMessageData.getDict

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.game_messages_panel.PlayerMessageData"
}

### gui.Scaleform.daapi.view.battle.shared.game_messages_panel.makeRegularFinishResultLabel

- Kind: function
- Signature: (finishReason, teamResult)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.Scaleform.daapi.view.battle.shared.game_messages_panel.namedtuple

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.Scaleform.daapi.view.battle.shared.game_messages_panel.toUpper

- Kind: function
- Signature: (string)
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

- gui.Scaleform.daapi.view.battle.shared.game_messages_panel.GAME_MESSAGES_CONSTS — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.game_messages_panel.GameMessagesPanelMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.game_messages_panel.GameMessagesPanelMeta.as_addMessageS (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.game_messages_panel.GameMessagesPanelMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.game_messages_panel.GameMessagesPanelMeta.as_clearMessagesS (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.game_messages_panel.GameMessagesPanelMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.game_messages_panel.GameMessagesPanelMeta.onMessageEnded (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.game_messages_panel.GameMessagesPanelMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.game_messages_panel.GameMessagesPanelMeta.onMessageHiding (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.game_messages_panel.GameMessagesPanelMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.game_messages_panel.GameMessagesPanelMeta.onMessagePhaseStarted (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.game_messages_panel.GameMessagesPanelMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.game_messages_panel.GameMessagesPanelMeta.onMessageStarted (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.game_messages_panel.GameMessagesPanelMeta — INHERITS → gui.Scaleform.framework.entities.BaseDAAPIComponent.BaseDAAPIComponent (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.game_messages_panel.GameMessagesPanel — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.game_messages_panel.GameMessagesPanel._addMessage (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.game_messages_panel.GameMessagesPanel — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.game_messages_panel.GameMessagesPanel._dispose (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.game_messages_panel.GameMessagesPanel — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.game_messages_panel.GameMessagesPanel._getMessageType (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.game_messages_panel.GameMessagesPanel — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.game_messages_panel.GameMessagesPanel._populate (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.game_messages_panel.GameMessagesPanel — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.game_messages_panel.GameMessagesPanel._sendEndGameMessage (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.game_messages_panel.GameMessagesPanel — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.game_messages_panel.GameMessagesPanel.onMessageEnded (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.game_messages_panel.GameMessagesPanel — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.game_messages_panel.GameMessagesPanel.onMessageHiding (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.game_messages_panel.GameMessagesPanel — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.game_messages_panel.GameMessagesPanel.onMessagePhaseStarted (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.game_messages_panel.GameMessagesPanel — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.game_messages_panel.GameMessagesPanel.onMessageStarted (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.game_messages_panel.GameMessagesPanel — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.game_messages_panel.GameMessagesPanel.sendEndGameMessage (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.game_messages_panel.GameMessagesPanel — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.game_messages_panel.GameMessagesPanel.setFlashObject (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.game_messages_panel.GameMessagesPanel — INHERITS → gui.Scaleform.daapi.view.meta.GameMessagesPanelMeta.GameMessagesPanelMeta (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.game_messages_panel.PlayerMessageData — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.game_messages_panel.PlayerMessageData.getDict (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.game_messages_panel.PlayerMessageData — INHERITS → gui.Scaleform.daapi.view.battle.shared.game_messages_panel.playerMessageData (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.game_messages_panel — IMPORTS → BattleReplay (Runtime module namespace reference)
- gui.Scaleform.daapi.view.battle.shared.game_messages_panel — IMPORTS → gui.battle_control.avatar_getter (Runtime module namespace reference)
- gui.Scaleform.daapi.view.battle.shared.game_messages_panel — IMPORTS → gui.impl.backport (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:26:20Z | runtime_introspection | Read-only REPL inventory: 26 symbols and 25 relationships.
