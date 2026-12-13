# gui.awards.event_dispatcher runtime API

- Module: gui.awards.event_dispatcher
- Status: runtime_inspected
- Last researched (UTC): 2026-12-12T22:42:55Z
- Symbols: 11
- Resources: 0

## Runtime symbols

### gui.awards.event_dispatcher

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 16, 
  "attribute_names": [
    "DynamicRewardWindow", 
    "showAwardWindow", 
    "showBoosterAward", 
    "showClanJoinAward", 
    "showDynamicAward", 
    "showRecruiterAward", 
    "showTelecomAward", 
    "showVehicleCollectorAward", 
    "showVehicleCollectorOfEverythingAward", 
    "specialAwards"
  ]
}

### gui.awards.event_dispatcher.DynamicRewardWindow

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_eventName", 
    "_initialize"
  ], 
  "bases": [
    "gui.impl.lobby.reward_window.RewardWindowBase"
  ]
}

### gui.awards.event_dispatcher.DynamicRewardWindow._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.awards.event_dispatcher.DynamicRewardWindow"
}

### gui.awards.event_dispatcher.showAwardWindow

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.awards.event_dispatcher.showBoosterAward

- Kind: function
- Signature: (booster)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.awards.event_dispatcher.showClanJoinAward

- Kind: function
- Signature: (clanAbbrev, clanName, clanDbID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.awards.event_dispatcher.showDynamicAward

- Kind: function
- Signature: (eventName, bonuses)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.awards.event_dispatcher.showRecruiterAward

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.awards.event_dispatcher.showTelecomAward

- Kind: function
- Signature: (vehicleDesrs, bundleID, hasCrew, hasBrotherhood)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.awards.event_dispatcher.showVehicleCollectorAward

- Kind: function
- Signature: (nationID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.awards.event_dispatcher.showVehicleCollectorOfEverythingAward

- Kind: function
- Signature: (*args)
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

- gui.awards.event_dispatcher.DynamicRewardWindow — DECLARES_METHOD → gui.awards.event_dispatcher.DynamicRewardWindow._initialize (Runtime class dictionary)
- gui.awards.event_dispatcher.DynamicRewardWindow — INHERITS → gui.impl.lobby.reward_window.RewardWindowBase (Runtime class __bases__)
- gui.awards.event_dispatcher — IMPORTS → gui.awards.special_achievement_awards (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-12T22:42:55Z | runtime_introspection | Read-only REPL inventory: 11 symbols and 3 relationships.
