# gui.wgnc.settings runtime API

- Module: gui.wgnc.settings
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:31:11Z
- Symbols: 7
- Resources: 0

## Runtime symbols

### gui.wgnc.settings

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 16, 
  "attribute_names": [
    "WGNC_DATA_PROXY_TYPE", 
    "WGNC_DEFAULT_ICON", 
    "WGNC_GUI_INVALID_SEQS", 
    "WGNC_GUI_TYPE", 
    "WGNC_POP_UP_BUTTON_WIDTH", 
    "WGNC_POP_UP_PRIORITIES", 
    "_WGNC_BG_TO_LOCAL", 
    "_WGNC_ICON_TO_LOCAL", 
    "convertToLocalBG", 
    "convertToLocalIcon"
  ]
}

### gui.wgnc.settings.WGNC_DATA_PROXY_TYPE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 29, 
  "attribute_names": [
    "BECOME_RECRUITER", 
    "CLAN_APP", 
    "CLAN_APP_ACCEPTED", 
    "CLAN_APP_ACCEPTED_FOR_MEMBERS", 
    "CLAN_APP_DECLINED", 
    "CLAN_APP_DECLINED_FOR_MEMBERS", 
    "CLAN_INVITE", 
    "CLAN_INVITES_CREATED", 
    "CLAN_INVITE_ACCEPTED", 
    "CLAN_INVITE_DECLINED", 
    "CLAN_SUPPLY_QUEST_UPDATE", 
    "INTEGRATED_AUCTION_RATE_BELOW_COMPETITIVE", 
    "INTEGRATED_AUCTION_RATE_ERROR", 
    "INTEGRATED_AUCTION_RATE_LOST", 
    "MAPBOX_EVENT_ENDED_NOTIFICATION", 
    "MAPBOX_EVENT_STARTED_NOTIFICATION", 
    "MAPBOX_REWARD_RECEIVED_NOTIFICATION", 
    "MAPBOX_SURVEY_AVAILABLE_NOTIFICATION", 
    "PAYMENT_METHOD_CHANGE_NOTIFICATION", 
    "SHOW_IN_BROWSER", 
    "SHOW_PROMO_TEASER", 
    "SHOW_REFERRAL_WINDOW", 
    "UNDEFINED", 
    "UPDATE_CLAN_NOTIFICATION", 
    "UPDATE_REFERRAL_BUBBLE"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.wgnc.settings.WGNC_DEFAULT_ICON

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.wgnc.settings.WGNC_GUI_TYPE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "BASIC_WINDOW", 
    "BROWSER", 
    "COMPLEX_WINDOW", 
    "POP_UP", 
    "UNDEFINED"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.wgnc.settings.WGNC_POP_UP_BUTTON_WIDTH

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### gui.wgnc.settings.convertToLocalBG

- Kind: function
- Signature: (icon)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.wgnc.settings.convertToLocalIcon

- Kind: function
- Signature: (icon)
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

- gui.wgnc.settings.WGNC_DATA_PROXY_TYPE — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.wgnc.settings.WGNC_GUI_TYPE — INHERITS → __builtin__.object (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:31:11Z | runtime_introspection | Read-only REPL inventory: 7 symbols and 2 relationships.
