# gui.impl.lobby.crew.dialogs.recruit_window.recruit_dialog_utils runtime API

- Module: gui.impl.lobby.crew.dialogs.recruit_window.recruit_dialog_utils
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:23:37Z
- Symbols: 8
- Resources: 0

## Runtime symbols

### gui.impl.lobby.crew.dialogs.recruit_window.recruit_dialog_utils

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 17, 
  "attribute_names": [
    "R", 
    "RECRUIT_BG_DYN", 
    "backport", 
    "getIcon", 
    "getIconBackground", 
    "getIconName", 
    "getSortedItems", 
    "getTitle", 
    "getTitleFromTokenData", 
    "recruit_helper", 
    "replaceHyphenToUnderscore"
  ]
}

### gui.impl.lobby.crew.dialogs.recruit_window.recruit_dialog_utils.getIcon

- Kind: function
- Signature: (iconName=, isFemale=False)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.impl.lobby.crew.dialogs.recruit_window.recruit_dialog_utils.getIconBackground

- Kind: function
- Signature: (resurceID=, dynIconName=, dynPath=ResAccessor(resId=36460, path=R.images.gui.maps.icons.tankmen.windows.recruits.r)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.impl.lobby.crew.dialogs.recruit_window.recruit_dialog_utils.getIconName

- Kind: function
- Signature: (iconID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.impl.lobby.crew.dialogs.recruit_window.recruit_dialog_utils.getSortedItems

- Kind: function
- Signature: (unsortedItems, itemsOrderedList)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.impl.lobby.crew.dialogs.recruit_window.recruit_dialog_utils.getTitle

- Kind: function
- Signature: (name=)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.impl.lobby.crew.dialogs.recruit_window.recruit_dialog_utils.getTitleFromTokenData

- Kind: function
- Signature: (tokenData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.impl.lobby.crew.dialogs.recruit_window.recruit_dialog_utils.replaceHyphenToUnderscore

- Kind: function
- Signature: (text)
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

- gui.impl.lobby.crew.dialogs.recruit_window.recruit_dialog_utils — IMPORTS → gui.impl.backport (Runtime module namespace reference)
- gui.impl.lobby.crew.dialogs.recruit_window.recruit_dialog_utils — IMPORTS → gui.server_events.recruit_helper (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-12T22:56:35Z | runtime_introspection | Read-only REPL inventory: 8 symbols and 2 relationships.
