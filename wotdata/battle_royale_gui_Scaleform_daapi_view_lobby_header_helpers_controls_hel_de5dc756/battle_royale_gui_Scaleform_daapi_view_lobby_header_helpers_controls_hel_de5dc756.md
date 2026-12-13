# battle_royale.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers runtime API

- Module: battle_royale.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:14:58Z
- Symbols: 20
- Resources: 0

## Runtime symbols

### battle_royale.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
  "attribute_names": [
    "BRTournamentLobbyHeaderHelper", 
    "BattleRoyaleLobbyFooter", 
    "BattleRoyaleLobbyHeaderHelper", 
    "DefaultLobbyHeaderHelper", 
    "R", 
    "absolute_import", 
    "getRoyaleFightBtnTooltipData"
  ]
}

### battle_royale.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.BRTournamentLobbyHeaderHelper

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "getFightControlTooltipData", 
    "getSquadControlTooltipData"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.DefaultLobbyHeaderHelper"
  ]
}

### battle_royale.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.BRTournamentLobbyHeaderHelper.getFightControlTooltipData

- Kind: method
- Signature: (cls, prbValidation, isInSquad, isFightBtnDisabled, isNavigationEnabled)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.BRTournamentLobbyHeaderHelper"
}

### battle_royale.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.BRTournamentLobbyHeaderHelper.getSquadControlTooltipData

- Kind: method
- Signature: (cls, prbValidation, isInSquad)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.BRTournamentLobbyHeaderHelper"
}

### battle_royale.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.BattleRoyaleLobbyFooter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_initChildren"
  ], 
  "bases": [
    "gui.impl.lobby.page.lobby_footer.LobbyFooter"
  ]
}

### battle_royale.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.BattleRoyaleLobbyFooter._initChildren

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.BattleRoyaleLobbyFooter"
}

### battle_royale.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.BattleRoyaleLobbyHeaderHelper

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "_IN_SQUAD_TOOLTIP_KEY", 
    "_OUT_SQUAD_TOOLTIP_KEY", 
    "_getDisabledFightTooltipData", 
    "getFooterType"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.DefaultLobbyHeaderHelper"
  ]
}

### battle_royale.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.BattleRoyaleLobbyHeaderHelper._getDisabledFightTooltipData

- Kind: method
- Signature: (cls, prbValidation, isInSquad)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.BattleRoyaleLobbyHeaderHelper"
}

### battle_royale.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.BattleRoyaleLobbyHeaderHelper.getFooterType

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.BattleRoyaleLobbyHeaderHelper"
}

### battle_royale.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.DefaultLobbyHeaderHelper

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "_IN_SQUAD_TOOLTIP_KEY", 
    "_OUT_SQUAD_TOOLTIP_KEY", 
    "_getCommonFightTooltipData", 
    "_getDisabledFightTooltipData", 
    "_getInSquadTooltipData", 
    "_getLobbyHeaderSuitableTypes", 
    "_getOutSquadTooltipData", 
    "getFightControlTooltipData", 
    "getFooterType", 
    "getHeaderType", 
    "getSquadControlTooltipData"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.ILobbyHeaderControlsHelper"
  ]
}

### battle_royale.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.DefaultLobbyHeaderHelper._getCommonFightTooltipData

- Kind: method
- Signature: (cls, _, __)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.DefaultLobbyHeaderHelper"
}

### battle_royale.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.DefaultLobbyHeaderHelper._getDisabledFightTooltipData

- Kind: method
- Signature: (cls, prbValidation, isInSquad)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.DefaultLobbyHeaderHelper"
}

### battle_royale.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.DefaultLobbyHeaderHelper._getInSquadTooltipData

- Kind: method
- Signature: (cls, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.DefaultLobbyHeaderHelper"
}

### battle_royale.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.DefaultLobbyHeaderHelper._getLobbyHeaderSuitableTypes

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.DefaultLobbyHeaderHelper"
}

### battle_royale.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.DefaultLobbyHeaderHelper._getOutSquadTooltipData

- Kind: method
- Signature: (cls, prbValidation)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.DefaultLobbyHeaderHelper"
}

### battle_royale.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.DefaultLobbyHeaderHelper.getFightControlTooltipData

- Kind: method
- Signature: (cls, prbValidation, isInSquad, isFightBtnDisabled, isNavigationEnabled)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.DefaultLobbyHeaderHelper"
}

### battle_royale.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.DefaultLobbyHeaderHelper.getFooterType

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.DefaultLobbyHeaderHelper"
}

### battle_royale.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.DefaultLobbyHeaderHelper.getHeaderType

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.DefaultLobbyHeaderHelper"
}

### battle_royale.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.DefaultLobbyHeaderHelper.getSquadControlTooltipData

- Kind: method
- Signature: (cls, prbValidation, isInSquad)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.DefaultLobbyHeaderHelper"
}

### battle_royale.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.getRoyaleFightBtnTooltipData

- Kind: function
- Signature: (result)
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

- battle_royale.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.BRTournamentLobbyHeaderHelper — DECLARES_METHOD → battle_royale.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.BRTournamentLobbyHeaderHelper.getFightControlTooltipData (Runtime class dictionary)
- battle_royale.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.BRTournamentLobbyHeaderHelper — DECLARES_METHOD → battle_royale.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.BRTournamentLobbyHeaderHelper.getSquadControlTooltipData (Runtime class dictionary)
- battle_royale.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.BRTournamentLobbyHeaderHelper — INHERITS → gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.DefaultLobbyHeaderHelper (Runtime class __bases__)
- battle_royale.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.BattleRoyaleLobbyFooter — DECLARES_METHOD → battle_royale.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.BattleRoyaleLobbyFooter._initChildren (Runtime class dictionary)
- battle_royale.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.BattleRoyaleLobbyFooter — INHERITS → gui.impl.lobby.page.lobby_footer.LobbyFooter (Runtime class __bases__)
- battle_royale.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.BattleRoyaleLobbyHeaderHelper — DECLARES_METHOD → battle_royale.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.BattleRoyaleLobbyHeaderHelper._getDisabledFightTooltipData (Runtime class dictionary)
- battle_royale.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.BattleRoyaleLobbyHeaderHelper — DECLARES_METHOD → battle_royale.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.BattleRoyaleLobbyHeaderHelper.getFooterType (Runtime class dictionary)
- battle_royale.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.BattleRoyaleLobbyHeaderHelper — INHERITS → gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.DefaultLobbyHeaderHelper (Runtime class __bases__)
- battle_royale.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.DefaultLobbyHeaderHelper — DECLARES_METHOD → battle_royale.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.DefaultLobbyHeaderHelper._getCommonFightTooltipData (Runtime class dictionary)
- battle_royale.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.DefaultLobbyHeaderHelper — DECLARES_METHOD → battle_royale.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.DefaultLobbyHeaderHelper._getDisabledFightTooltipData (Runtime class dictionary)
- battle_royale.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.DefaultLobbyHeaderHelper — DECLARES_METHOD → battle_royale.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.DefaultLobbyHeaderHelper._getInSquadTooltipData (Runtime class dictionary)
- battle_royale.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.DefaultLobbyHeaderHelper — DECLARES_METHOD → battle_royale.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.DefaultLobbyHeaderHelper._getLobbyHeaderSuitableTypes (Runtime class dictionary)
- battle_royale.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.DefaultLobbyHeaderHelper — DECLARES_METHOD → battle_royale.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.DefaultLobbyHeaderHelper._getOutSquadTooltipData (Runtime class dictionary)
- battle_royale.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.DefaultLobbyHeaderHelper — DECLARES_METHOD → battle_royale.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.DefaultLobbyHeaderHelper.getFightControlTooltipData (Runtime class dictionary)
- battle_royale.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.DefaultLobbyHeaderHelper — DECLARES_METHOD → battle_royale.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.DefaultLobbyHeaderHelper.getFooterType (Runtime class dictionary)
- battle_royale.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.DefaultLobbyHeaderHelper — DECLARES_METHOD → battle_royale.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.DefaultLobbyHeaderHelper.getHeaderType (Runtime class dictionary)
- battle_royale.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.DefaultLobbyHeaderHelper — DECLARES_METHOD → battle_royale.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.DefaultLobbyHeaderHelper.getSquadControlTooltipData (Runtime class dictionary)
- battle_royale.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.DefaultLobbyHeaderHelper — INHERITS → gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.ILobbyHeaderControlsHelper (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-12T22:38:12Z | runtime_introspection | Read-only REPL inventory: 20 symbols and 18 relationships.
