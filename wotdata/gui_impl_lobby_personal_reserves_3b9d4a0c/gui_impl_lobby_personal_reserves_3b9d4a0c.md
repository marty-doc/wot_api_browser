# gui.impl.lobby.personal_reserves runtime API

- Module: gui.impl.lobby.personal_reserves
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:24:32Z
- Symbols: 27
- Resources: 0

## Runtime symbols

### gui.impl.lobby.personal_reserves

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 27, 
  "attribute_names": [
    "IGoodiesCache", 
    "ViewFlags", 
    "_CLAN_RESERVE_TO_GUI_TYPE", 
    "boosterActivationFlow", 
    "booster_tooltip", 
    "closeViewsWithFlags", 
    "getBusinessHandlers", 
    "getContextMenuHandlers", 
    "getStateMachineRegistrators", 
    "getStrongholdClanCardUrl", 
    "getViewSettings", 
    "personal_reserves_dialogs", 
    "personal_reserves_utils", 
    "quest_booster_tooltip", 
    "replace_none_kwargs", 
    "reserves_activation_view", 
    "reserves_constants", 
    "showStrongholds", 
    "states", 
    "tooltips"
  ]
}

### gui.impl.lobby.personal_reserves.IGoodiesCache

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 16, 
  "attribute_names": [
    "clear", 
    "fini", 
    "getDemountKit", 
    "getDemountKits", 
    "getDiscount", 
    "getDiscounts", 
    "getGoodie", 
    "getGoodieByID", 
    "getItemByTargetValue", 
    "getMentoringLicense", 
    "getMentoringLicenses", 
    "getRecertificationForm", 
    "getRecertificationForms", 
    "init"
  ], 
  "bases": [
    "skeletons.gui.goodies.IBoostersStateProvider"
  ]
}

### gui.impl.lobby.personal_reserves.IGoodiesCache.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_reserves.IGoodiesCache"
}

### gui.impl.lobby.personal_reserves.IGoodiesCache.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_reserves.IGoodiesCache"
}

### gui.impl.lobby.personal_reserves.IGoodiesCache.getDemountKit

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_reserves.IGoodiesCache"
}

### gui.impl.lobby.personal_reserves.IGoodiesCache.getDemountKits

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_reserves.IGoodiesCache"
}

### gui.impl.lobby.personal_reserves.IGoodiesCache.getDiscount

- Kind: method
- Signature: (self, discoutID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_reserves.IGoodiesCache"
}

### gui.impl.lobby.personal_reserves.IGoodiesCache.getDiscounts

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_reserves.IGoodiesCache"
}

### gui.impl.lobby.personal_reserves.IGoodiesCache.getGoodie

- Kind: method
- Signature: (self, goodieID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_reserves.IGoodiesCache"
}

### gui.impl.lobby.personal_reserves.IGoodiesCache.getGoodieByID

- Kind: method
- Signature: (self, goodieID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_reserves.IGoodiesCache"
}

### gui.impl.lobby.personal_reserves.IGoodiesCache.getItemByTargetValue

- Kind: method
- Signature: (self, targetValue)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_reserves.IGoodiesCache"
}

### gui.impl.lobby.personal_reserves.IGoodiesCache.getMentoringLicense

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_reserves.IGoodiesCache"
}

### gui.impl.lobby.personal_reserves.IGoodiesCache.getMentoringLicenses

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_reserves.IGoodiesCache"
}

### gui.impl.lobby.personal_reserves.IGoodiesCache.getRecertificationForm

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_reserves.IGoodiesCache"
}

### gui.impl.lobby.personal_reserves.IGoodiesCache.getRecertificationForms

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_reserves.IGoodiesCache"
}

### gui.impl.lobby.personal_reserves.IGoodiesCache.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_reserves.IGoodiesCache"
}

### gui.impl.lobby.personal_reserves.ViewFlags

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "LOBBY_SUB_VIEW", 
    "LOBBY_TOP_SUB_VIEW", 
    "MAIN_VIEW", 
    "OLD_STYLE_VIEW", 
    "POP_OVER_DECORATOR", 
    "VIEW", 
    "VIEW_TYPE_MASK", 
    "WINDOW_DECORATOR", 
    "getViewType"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### gui.impl.lobby.personal_reserves.ViewFlags.getViewType

- Kind: method
- Signature: (cls, flags)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_reserves.ViewFlags"
}

### gui.impl.lobby.personal_reserves.boosterActivationFlow

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.impl.lobby.personal_reserves.closeViewsWithFlags

- Kind: function
- Signature: (ignoreViews, viewFlags)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.impl.lobby.personal_reserves.getBusinessHandlers

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.impl.lobby.personal_reserves.getContextMenuHandlers

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.impl.lobby.personal_reserves.getStateMachineRegistrators

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.impl.lobby.personal_reserves.getStrongholdClanCardUrl

- Kind: function
- Signature: (clanDBID=)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.impl.lobby.personal_reserves.getViewSettings

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.impl.lobby.personal_reserves.replace_none_kwargs

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.impl.lobby.personal_reserves.showStrongholds

- Kind: function
- Signature: (url=, reloadView=False)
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

- gui.impl.lobby.personal_reserves.IGoodiesCache — DECLARES_METHOD → gui.impl.lobby.personal_reserves.IGoodiesCache.clear (Runtime class dictionary)
- gui.impl.lobby.personal_reserves.IGoodiesCache — DECLARES_METHOD → gui.impl.lobby.personal_reserves.IGoodiesCache.fini (Runtime class dictionary)
- gui.impl.lobby.personal_reserves.IGoodiesCache — DECLARES_METHOD → gui.impl.lobby.personal_reserves.IGoodiesCache.getDemountKit (Runtime class dictionary)
- gui.impl.lobby.personal_reserves.IGoodiesCache — DECLARES_METHOD → gui.impl.lobby.personal_reserves.IGoodiesCache.getDemountKits (Runtime class dictionary)
- gui.impl.lobby.personal_reserves.IGoodiesCache — DECLARES_METHOD → gui.impl.lobby.personal_reserves.IGoodiesCache.getDiscount (Runtime class dictionary)
- gui.impl.lobby.personal_reserves.IGoodiesCache — DECLARES_METHOD → gui.impl.lobby.personal_reserves.IGoodiesCache.getDiscounts (Runtime class dictionary)
- gui.impl.lobby.personal_reserves.IGoodiesCache — DECLARES_METHOD → gui.impl.lobby.personal_reserves.IGoodiesCache.getGoodie (Runtime class dictionary)
- gui.impl.lobby.personal_reserves.IGoodiesCache — DECLARES_METHOD → gui.impl.lobby.personal_reserves.IGoodiesCache.getGoodieByID (Runtime class dictionary)
- gui.impl.lobby.personal_reserves.IGoodiesCache — DECLARES_METHOD → gui.impl.lobby.personal_reserves.IGoodiesCache.getItemByTargetValue (Runtime class dictionary)
- gui.impl.lobby.personal_reserves.IGoodiesCache — DECLARES_METHOD → gui.impl.lobby.personal_reserves.IGoodiesCache.getMentoringLicense (Runtime class dictionary)
- gui.impl.lobby.personal_reserves.IGoodiesCache — DECLARES_METHOD → gui.impl.lobby.personal_reserves.IGoodiesCache.getMentoringLicenses (Runtime class dictionary)
- gui.impl.lobby.personal_reserves.IGoodiesCache — DECLARES_METHOD → gui.impl.lobby.personal_reserves.IGoodiesCache.getRecertificationForm (Runtime class dictionary)
- gui.impl.lobby.personal_reserves.IGoodiesCache — DECLARES_METHOD → gui.impl.lobby.personal_reserves.IGoodiesCache.getRecertificationForms (Runtime class dictionary)
- gui.impl.lobby.personal_reserves.IGoodiesCache — DECLARES_METHOD → gui.impl.lobby.personal_reserves.IGoodiesCache.init (Runtime class dictionary)
- gui.impl.lobby.personal_reserves.IGoodiesCache — INHERITS → skeletons.gui.goodies.IBoostersStateProvider (Runtime class __bases__)
- gui.impl.lobby.personal_reserves.ViewFlags — DECLARES_METHOD → gui.impl.lobby.personal_reserves.ViewFlags.getViewType (Runtime class dictionary)
- gui.impl.lobby.personal_reserves.ViewFlags — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.impl.lobby.personal_reserves.replace_none_kwargs — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.personal_reserves — IMPORTS → gui.impl.lobby.personal_reserves.booster_tooltip (Runtime module namespace reference)
- gui.impl.lobby.personal_reserves — IMPORTS → gui.impl.lobby.personal_reserves.personal_reserves_dialogs (Runtime module namespace reference)
- gui.impl.lobby.personal_reserves — IMPORTS → gui.impl.lobby.personal_reserves.personal_reserves_utils (Runtime module namespace reference)
- gui.impl.lobby.personal_reserves — IMPORTS → gui.impl.lobby.personal_reserves.quest_booster_tooltip (Runtime module namespace reference)
- gui.impl.lobby.personal_reserves — IMPORTS → gui.impl.lobby.personal_reserves.reserves_activation_view (Runtime module namespace reference)
- gui.impl.lobby.personal_reserves — IMPORTS → gui.impl.lobby.personal_reserves.reserves_constants (Runtime module namespace reference)
- gui.impl.lobby.personal_reserves — IMPORTS → gui.impl.lobby.personal_reserves.states (Runtime module namespace reference)
- gui.impl.lobby.personal_reserves — IMPORTS → gui.impl.lobby.personal_reserves.tooltips (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-12T23:00:55Z | runtime_introspection | Read-only REPL inventory: 27 symbols and 26 relationships.
