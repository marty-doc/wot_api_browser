# gui.impl.lobby.crew.dialogs.recruit_window.recruit_dialog_utils runtime API

- Module: gui.impl.lobby.crew.dialogs.recruit_window.recruit_dialog_utils
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:19:55Z
- Symbols: 8
- Resources: 0

## Runtime symbols

### gui.impl.lobby.crew.dialogs.recruit_window.recruit_dialog_utils

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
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
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "iconName", 
      "isFemale"
    ], 
    "code_flags": 67, 
    "defaults": [
      "", 
      "False"
    ], 
    "filename": "scripts/client/gui/impl/lobby/crew/dialogs/recruit_window/recruit_dialog_utils.py", 
    "first_line": 31, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.dialogs.recruit_window.recruit_dialog_utils.getIconBackground

- Kind: function
- Signature: (resurceID=, dynIconName=, dynPath=ResAccessor(resId=36631, path=R.images.gui.maps.icons.tankmen.windows.recruits.r)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "resurceID", 
      "dynIconName", 
      "dynPath"
    ], 
    "code_flags": 67, 
    "defaults": [
      "", 
      "", 
      "<default:_wulf.ResAccessor>"
    ], 
    "filename": "scripts/client/gui/impl/lobby/crew/dialogs/recruit_window/recruit_dialog_utils.py", 
    "first_line": 46, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.dialogs.recruit_window.recruit_dialog_utils.getIconName

- Kind: function
- Signature: (iconID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "iconID"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/dialogs/recruit_window/recruit_dialog_utils.py", 
    "first_line": 27, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.dialogs.recruit_window.recruit_dialog_utils.getSortedItems

- Kind: function
- Signature: (unsortedItems, itemsOrderedList)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "unsortedItems", 
      "itemsOrderedList"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/dialogs/recruit_window/recruit_dialog_utils.py", 
    "first_line": 57, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.dialogs.recruit_window.recruit_dialog_utils.getTitle

- Kind: function
- Signature: (name=)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "name"
    ], 
    "code_flags": 67, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/impl/lobby/crew/dialogs/recruit_window/recruit_dialog_utils.py", 
    "first_line": 10, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.dialogs.recruit_window.recruit_dialog_utils.getTitleFromTokenData

- Kind: function
- Signature: (tokenData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "tokenData"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/dialogs/recruit_window/recruit_dialog_utils.py", 
    "first_line": 18, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.dialogs.recruit_window.recruit_dialog_utils.replaceHyphenToUnderscore

- Kind: function
- Signature: (text)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "text"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/functions.py", 
    "first_line": 408, 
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

- gui.impl.lobby.crew.dialogs.recruit_window.recruit_dialog_utils — IMPORTS → gui.impl.backport (Runtime module namespace reference)
- gui.impl.lobby.crew.dialogs.recruit_window.recruit_dialog_utils — IMPORTS → gui.server_events.recruit_helper (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:19:55Z | runtime_introspection | Read-only REPL inventory: 8 symbols and 2 relationships.
