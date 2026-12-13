# gui.Scaleform.daapi.view.battle.shared.stats_exchange.player runtime API

- Module: gui.Scaleform.daapi.view.battle.shared.stats_exchange.player
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:26:30Z
- Symbols: 18
- Resources: 0

## Runtime symbols

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.player

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 16, 
  "attribute_names": [
    "INVITATION_DELIVERY_STATUS", 
    "InvitationStatusComponent", 
    "InvitationsExchangeBlock", 
    "PLAYER_STATUS", 
    "PlayerStatusComponent", 
    "SoftException", 
    "UserTagsItemData", 
    "UsersTagsListExchangeData", 
    "absolute_import", 
    "broker"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.player.INVITATION_DELIVERY_STATUS

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "FORBIDDEN_BY_RECEIVER", 
    "FORBIDDEN_BY_SENDER", 
    "NONE", 
    "RECEIVED_FROM", 
    "RECEIVED_INACTIVE", 
    "SENT_INACTIVE", 
    "SENT_TO"
  ], 
  "bases": [
    "shared_utils.BitmaskHelper"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.player.InvitationStatusComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.stats_exchange.broker.StatusComponent"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.player.InvitationsExchangeBlock

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "addSortIDs", 
    "addTotalStats"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.stats_exchange.broker.ExchangeBlock"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.player.InvitationsExchangeBlock.addSortIDs

- Kind: method
- Signature: (self, arenaDP, *flags)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.stats_exchange.player.InvitationsExchangeBlock"
}

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.player.InvitationsExchangeBlock.addTotalStats

- Kind: method
- Signature: (self, stats)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.stats_exchange.player.InvitationsExchangeBlock"
}

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.player.PLAYER_STATUS

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "DEFAULT", 
    "IS_ACTION_DISABLED", 
    "IS_PLAYER_SELECTED", 
    "IS_SQUAD_MAN", 
    "IS_SQUAD_PERSONAL", 
    "IS_TEAM_KILLER", 
    "IS_VOIP_DISABLED"
  ], 
  "bases": [
    "shared_utils.BitmaskHelper"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.player.PlayerStatusComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.stats_exchange.broker.StatusComponent"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.player.SoftException

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [], 
  "bases": [
    "exceptions.Exception"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.player.UserTagsItemData

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "_avatarSessionID", 
    "_igrType", 
    "_tags", 
    "addUserTags", 
    "addVehicleInfo", 
    "clear", 
    "destroy", 
    "get"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.stats_exchange.broker.VehicleComponent"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.player.UserTagsItemData.addUserTags

- Kind: method
- Signature: (self, tags)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.stats_exchange.player.UserTagsItemData"
}

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.player.UserTagsItemData.addVehicleInfo

- Kind: method
- Signature: (self, vInfoVO)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.stats_exchange.player.UserTagsItemData"
}

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.player.UserTagsItemData.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.stats_exchange.player.UserTagsItemData"
}

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.player.UserTagsItemData.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.stats_exchange.player.UserTagsItemData"
}

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.player.UserTagsItemData.get

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.stats_exchange.player.UserTagsItemData"
}

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.player.UsersTagsListExchangeData

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "addSortIDs", 
    "addTotalStats"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.stats_exchange.broker.ExchangeBlock"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.player.UsersTagsListExchangeData.addSortIDs

- Kind: method
- Signature: (self, arenaDP, *flags)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.stats_exchange.player.UsersTagsListExchangeData"
}

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.player.UsersTagsListExchangeData.addTotalStats

- Kind: method
- Signature: (self, stats)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.stats_exchange.player.UsersTagsListExchangeData"
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- gui.Scaleform.daapi.view.battle.shared.stats_exchange.player.INVITATION_DELIVERY_STATUS — INHERITS → shared_utils.BitmaskHelper (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.player.InvitationStatusComponent — INHERITS → gui.Scaleform.daapi.view.battle.shared.stats_exchange.broker.StatusComponent (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.player.InvitationsExchangeBlock — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.stats_exchange.player.InvitationsExchangeBlock.addSortIDs (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.player.InvitationsExchangeBlock — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.stats_exchange.player.InvitationsExchangeBlock.addTotalStats (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.player.InvitationsExchangeBlock — INHERITS → gui.Scaleform.daapi.view.battle.shared.stats_exchange.broker.ExchangeBlock (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.player.PLAYER_STATUS — INHERITS → shared_utils.BitmaskHelper (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.player.PlayerStatusComponent — INHERITS → gui.Scaleform.daapi.view.battle.shared.stats_exchange.broker.StatusComponent (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.player.SoftException — INHERITS → exceptions.Exception (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.player.UserTagsItemData — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.stats_exchange.player.UserTagsItemData.addUserTags (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.player.UserTagsItemData — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.stats_exchange.player.UserTagsItemData.addVehicleInfo (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.player.UserTagsItemData — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.stats_exchange.player.UserTagsItemData.clear (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.player.UserTagsItemData — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.stats_exchange.player.UserTagsItemData.destroy (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.player.UserTagsItemData — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.stats_exchange.player.UserTagsItemData.get (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.player.UserTagsItemData — INHERITS → gui.Scaleform.daapi.view.battle.shared.stats_exchange.broker.VehicleComponent (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.player.UsersTagsListExchangeData — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.stats_exchange.player.UsersTagsListExchangeData.addSortIDs (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.player.UsersTagsListExchangeData — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.stats_exchange.player.UsersTagsListExchangeData.addTotalStats (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.player.UsersTagsListExchangeData — INHERITS → gui.Scaleform.daapi.view.battle.shared.stats_exchange.broker.ExchangeBlock (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.player — IMPORTS → gui.Scaleform.daapi.view.battle.shared.stats_exchange.broker (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:26:30Z | runtime_introspection | Read-only REPL inventory: 18 symbols and 18 relationships.
