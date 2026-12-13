# last_stand.gui.scaleform.daapi.view.meta.LSPlayersPanelMeta runtime API

- Module: last_stand.gui.scaleform.daapi.view.meta.LSPlayersPanelMeta
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:33:36Z
- Symbols: 27
- Resources: 0

## Runtime symbols

### last_stand.gui.scaleform.daapi.view.meta.LSPlayersPanelMeta

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "LSPlayersPanelMeta", 
    "PlayersPanel"
  ]
}

### last_stand.gui.scaleform.daapi.view.meta.LSPlayersPanelMeta.LSPlayersPanelMeta

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "as_setIsTalkS", 
    "as_setPlayerDeadS", 
    "as_setPlayerPanelHpS", 
    "as_setPlayerPanelInfoS", 
    "as_setPostmortemS", 
    "as_setVoiceChatActivatedS", 
    "as_setVoiceChatAvailableS", 
    "as_setVoiceChatBindingsS", 
    "as_setVoiceChatEnabledS", 
    "onTalkDown", 
    "onTalkUp", 
    "onVoiceChatClick"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.classic.players_panel.PlayersPanel"
  ]
}

### last_stand.gui.scaleform.daapi.view.meta.LSPlayersPanelMeta.LSPlayersPanelMeta.as_setIsTalkS

- Kind: method
- Signature: (self, isTalk)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.meta.LSPlayersPanelMeta.LSPlayersPanelMeta"
}

### last_stand.gui.scaleform.daapi.view.meta.LSPlayersPanelMeta.LSPlayersPanelMeta.as_setPlayerDeadS

- Kind: method
- Signature: (self, vehID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.meta.LSPlayersPanelMeta.LSPlayersPanelMeta"
}

### last_stand.gui.scaleform.daapi.view.meta.LSPlayersPanelMeta.LSPlayersPanelMeta.as_setPlayerPanelHpS

- Kind: method
- Signature: (self, vehID, hpMax, hpCurrent)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.meta.LSPlayersPanelMeta.LSPlayersPanelMeta"
}

### last_stand.gui.scaleform.daapi.view.meta.LSPlayersPanelMeta.LSPlayersPanelMeta.as_setPlayerPanelInfoS

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.meta.LSPlayersPanelMeta.LSPlayersPanelMeta"
}

### last_stand.gui.scaleform.daapi.view.meta.LSPlayersPanelMeta.LSPlayersPanelMeta.as_setPostmortemS

- Kind: method
- Signature: (self, isPostmortem)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.meta.LSPlayersPanelMeta.LSPlayersPanelMeta"
}

### last_stand.gui.scaleform.daapi.view.meta.LSPlayersPanelMeta.LSPlayersPanelMeta.as_setVoiceChatActivatedS

- Kind: method
- Signature: (self, isActivated)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.meta.LSPlayersPanelMeta.LSPlayersPanelMeta"
}

### last_stand.gui.scaleform.daapi.view.meta.LSPlayersPanelMeta.LSPlayersPanelMeta.as_setVoiceChatAvailableS

- Kind: method
- Signature: (self, isAvailable)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.meta.LSPlayersPanelMeta.LSPlayersPanelMeta"
}

### last_stand.gui.scaleform.daapi.view.meta.LSPlayersPanelMeta.LSPlayersPanelMeta.as_setVoiceChatBindingsS

- Kind: method
- Signature: (self, chatBind, talkBind)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.meta.LSPlayersPanelMeta.LSPlayersPanelMeta"
}

### last_stand.gui.scaleform.daapi.view.meta.LSPlayersPanelMeta.LSPlayersPanelMeta.as_setVoiceChatEnabledS

- Kind: method
- Signature: (self, isEnabled)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.meta.LSPlayersPanelMeta.LSPlayersPanelMeta"
}

### last_stand.gui.scaleform.daapi.view.meta.LSPlayersPanelMeta.LSPlayersPanelMeta.onTalkDown

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.meta.LSPlayersPanelMeta.LSPlayersPanelMeta"
}

### last_stand.gui.scaleform.daapi.view.meta.LSPlayersPanelMeta.LSPlayersPanelMeta.onTalkUp

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.meta.LSPlayersPanelMeta.LSPlayersPanelMeta"
}

### last_stand.gui.scaleform.daapi.view.meta.LSPlayersPanelMeta.LSPlayersPanelMeta.onVoiceChatClick

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.meta.LSPlayersPanelMeta.LSPlayersPanelMeta"
}

### last_stand.gui.scaleform.daapi.view.meta.LSPlayersPanelMeta.PlayersPanel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 18, 
  "attribute_names": [
    "_PlayersPanel__onBattleCommunicationSettingsChanged", 
    "_PlayersPanel__onSettingsChanged", 
    "_PlayersPanel__setMode", 
    "_dispose", 
    "_handleNextMode", 
    "_handleShowExtendedInfo", 
    "_populate", 
    "battleCommunications", 
    "guiSessionProvider", 
    "setInitialMode", 
    "setLargeMode", 
    "settingsCore", 
    "switchToOtherPlayer", 
    "tryToSetPanelModeByMouse", 
    "updateVehicleHealth"
  ], 
  "bases": [
    "gui.battle_control.controllers.battle_field_ctrl.IBattleFieldListener", 
    "gui.Scaleform.daapi.view.meta.PlayersPanelMeta.PlayersPanelMeta", 
    "gui.battle_control.controllers.period_ctrl.IAbstractPeriodView"
  ]
}

### last_stand.gui.scaleform.daapi.view.meta.LSPlayersPanelMeta.PlayersPanel._PlayersPanel__onBattleCommunicationSettingsChanged

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.meta.LSPlayersPanelMeta.PlayersPanel"
}

### last_stand.gui.scaleform.daapi.view.meta.LSPlayersPanelMeta.PlayersPanel._PlayersPanel__onSettingsChanged

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.meta.LSPlayersPanelMeta.PlayersPanel"
}

### last_stand.gui.scaleform.daapi.view.meta.LSPlayersPanelMeta.PlayersPanel._PlayersPanel__setMode

- Kind: method
- Signature: (self, mode)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.meta.LSPlayersPanelMeta.PlayersPanel"
}

### last_stand.gui.scaleform.daapi.view.meta.LSPlayersPanelMeta.PlayersPanel._dispose

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.meta.LSPlayersPanelMeta.PlayersPanel"
}

### last_stand.gui.scaleform.daapi.view.meta.LSPlayersPanelMeta.PlayersPanel._handleNextMode

- Kind: method
- Signature: (self, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.meta.LSPlayersPanelMeta.PlayersPanel"
}

### last_stand.gui.scaleform.daapi.view.meta.LSPlayersPanelMeta.PlayersPanel._handleShowExtendedInfo

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.meta.LSPlayersPanelMeta.PlayersPanel"
}

### last_stand.gui.scaleform.daapi.view.meta.LSPlayersPanelMeta.PlayersPanel._populate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.meta.LSPlayersPanelMeta.PlayersPanel"
}

### last_stand.gui.scaleform.daapi.view.meta.LSPlayersPanelMeta.PlayersPanel.setInitialMode

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.meta.LSPlayersPanelMeta.PlayersPanel"
}

### last_stand.gui.scaleform.daapi.view.meta.LSPlayersPanelMeta.PlayersPanel.setLargeMode

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.meta.LSPlayersPanelMeta.PlayersPanel"
}

### last_stand.gui.scaleform.daapi.view.meta.LSPlayersPanelMeta.PlayersPanel.switchToOtherPlayer

- Kind: method
- Signature: (self, vehicleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.meta.LSPlayersPanelMeta.PlayersPanel"
}

### last_stand.gui.scaleform.daapi.view.meta.LSPlayersPanelMeta.PlayersPanel.tryToSetPanelModeByMouse

- Kind: method
- Signature: (self, panelMode)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.meta.LSPlayersPanelMeta.PlayersPanel"
}

### last_stand.gui.scaleform.daapi.view.meta.LSPlayersPanelMeta.PlayersPanel.updateVehicleHealth

- Kind: method
- Signature: (self, vehicleID, newHealth, maxHealth)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.meta.LSPlayersPanelMeta.PlayersPanel"
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- last_stand.gui.scaleform.daapi.view.meta.LSPlayersPanelMeta.LSPlayersPanelMeta — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.meta.LSPlayersPanelMeta.LSPlayersPanelMeta.as_setIsTalkS (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.meta.LSPlayersPanelMeta.LSPlayersPanelMeta — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.meta.LSPlayersPanelMeta.LSPlayersPanelMeta.as_setPlayerDeadS (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.meta.LSPlayersPanelMeta.LSPlayersPanelMeta — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.meta.LSPlayersPanelMeta.LSPlayersPanelMeta.as_setPlayerPanelHpS (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.meta.LSPlayersPanelMeta.LSPlayersPanelMeta — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.meta.LSPlayersPanelMeta.LSPlayersPanelMeta.as_setPlayerPanelInfoS (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.meta.LSPlayersPanelMeta.LSPlayersPanelMeta — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.meta.LSPlayersPanelMeta.LSPlayersPanelMeta.as_setPostmortemS (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.meta.LSPlayersPanelMeta.LSPlayersPanelMeta — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.meta.LSPlayersPanelMeta.LSPlayersPanelMeta.as_setVoiceChatActivatedS (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.meta.LSPlayersPanelMeta.LSPlayersPanelMeta — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.meta.LSPlayersPanelMeta.LSPlayersPanelMeta.as_setVoiceChatAvailableS (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.meta.LSPlayersPanelMeta.LSPlayersPanelMeta — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.meta.LSPlayersPanelMeta.LSPlayersPanelMeta.as_setVoiceChatBindingsS (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.meta.LSPlayersPanelMeta.LSPlayersPanelMeta — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.meta.LSPlayersPanelMeta.LSPlayersPanelMeta.as_setVoiceChatEnabledS (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.meta.LSPlayersPanelMeta.LSPlayersPanelMeta — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.meta.LSPlayersPanelMeta.LSPlayersPanelMeta.onTalkDown (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.meta.LSPlayersPanelMeta.LSPlayersPanelMeta — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.meta.LSPlayersPanelMeta.LSPlayersPanelMeta.onTalkUp (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.meta.LSPlayersPanelMeta.LSPlayersPanelMeta — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.meta.LSPlayersPanelMeta.LSPlayersPanelMeta.onVoiceChatClick (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.meta.LSPlayersPanelMeta.LSPlayersPanelMeta — INHERITS → gui.Scaleform.daapi.view.battle.classic.players_panel.PlayersPanel (Runtime class __bases__)
- last_stand.gui.scaleform.daapi.view.meta.LSPlayersPanelMeta.PlayersPanel — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.meta.LSPlayersPanelMeta.PlayersPanel._PlayersPanel__onBattleCommunicationSettingsChanged (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.meta.LSPlayersPanelMeta.PlayersPanel — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.meta.LSPlayersPanelMeta.PlayersPanel._PlayersPanel__onSettingsChanged (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.meta.LSPlayersPanelMeta.PlayersPanel — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.meta.LSPlayersPanelMeta.PlayersPanel._PlayersPanel__setMode (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.meta.LSPlayersPanelMeta.PlayersPanel — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.meta.LSPlayersPanelMeta.PlayersPanel._dispose (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.meta.LSPlayersPanelMeta.PlayersPanel — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.meta.LSPlayersPanelMeta.PlayersPanel._handleNextMode (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.meta.LSPlayersPanelMeta.PlayersPanel — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.meta.LSPlayersPanelMeta.PlayersPanel._handleShowExtendedInfo (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.meta.LSPlayersPanelMeta.PlayersPanel — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.meta.LSPlayersPanelMeta.PlayersPanel._populate (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.meta.LSPlayersPanelMeta.PlayersPanel — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.meta.LSPlayersPanelMeta.PlayersPanel.setInitialMode (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.meta.LSPlayersPanelMeta.PlayersPanel — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.meta.LSPlayersPanelMeta.PlayersPanel.setLargeMode (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.meta.LSPlayersPanelMeta.PlayersPanel — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.meta.LSPlayersPanelMeta.PlayersPanel.switchToOtherPlayer (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.meta.LSPlayersPanelMeta.PlayersPanel — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.meta.LSPlayersPanelMeta.PlayersPanel.tryToSetPanelModeByMouse (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.meta.LSPlayersPanelMeta.PlayersPanel — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.meta.LSPlayersPanelMeta.PlayersPanel.updateVehicleHealth (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.meta.LSPlayersPanelMeta.PlayersPanel — INHERITS → gui.Scaleform.daapi.view.meta.PlayersPanelMeta.PlayersPanelMeta (Runtime class __bases__)
- last_stand.gui.scaleform.daapi.view.meta.LSPlayersPanelMeta.PlayersPanel — INHERITS → gui.battle_control.controllers.battle_field_ctrl.IBattleFieldListener (Runtime class __bases__)
- last_stand.gui.scaleform.daapi.view.meta.LSPlayersPanelMeta.PlayersPanel — INHERITS → gui.battle_control.controllers.period_ctrl.IAbstractPeriodView (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:33:36Z | runtime_introspection | Read-only REPL inventory: 27 symbols and 28 relationships.
