# grinch.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers runtime API

- Module: grinch.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:04:44Z
- Symbols: 19
- Resources: 0

## Runtime symbols

### grinch.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "DefaultLobbyHeaderHelper", 
    "GrinchLobbyHeader", 
    "GrinchLobbyHeaderHelper", 
    "R", 
    "TYPE_CHECKING", 
    "absolute_import", 
    "getGrinchFightBtnTooltipData"
  ]
}

### grinch.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.DefaultLobbyHeaderHelper

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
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

### grinch.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.DefaultLobbyHeaderHelper._getCommonFightTooltipData

- Kind: method
- Signature: (cls, _, __)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.DefaultLobbyHeaderHelper", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "_", 
      "__"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/header/helpers/controls_helpers.py", 
    "first_line": 104, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.DefaultLobbyHeaderHelper._getDisabledFightTooltipData

- Kind: method
- Signature: (cls, prbValidation, isInSquad)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.DefaultLobbyHeaderHelper", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "prbValidation", 
      "isInSquad"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/header/helpers/controls_helpers.py", 
    "first_line": 108, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.DefaultLobbyHeaderHelper._getInSquadTooltipData

- Kind: method
- Signature: (cls, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.DefaultLobbyHeaderHelper", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "_"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/header/helpers/controls_helpers.py", 
    "first_line": 112, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.DefaultLobbyHeaderHelper._getLobbyHeaderSuitableTypes

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.DefaultLobbyHeaderHelper", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/header/helpers/controls_helpers.py", 
    "first_line": 124, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.DefaultLobbyHeaderHelper._getOutSquadTooltipData

- Kind: method
- Signature: (cls, prbValidation)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.DefaultLobbyHeaderHelper", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "prbValidation"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/header/helpers/controls_helpers.py", 
    "first_line": 118, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.DefaultLobbyHeaderHelper.getFightControlTooltipData

- Kind: method
- Signature: (cls, prbValidation, isInSquad, isFightBtnDisabled, isNavigationEnabled)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.DefaultLobbyHeaderHelper", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "cls", 
      "prbValidation", 
      "isInSquad", 
      "isFightBtnDisabled", 
      "isNavigationEnabled"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/header/helpers/controls_helpers.py", 
    "first_line": 84, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.DefaultLobbyHeaderHelper.getFooterType

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.DefaultLobbyHeaderHelper", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/header/helpers/controls_helpers.py", 
    "first_line": 99, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.DefaultLobbyHeaderHelper.getHeaderType

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.DefaultLobbyHeaderHelper", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/header/helpers/controls_helpers.py", 
    "first_line": 90, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.DefaultLobbyHeaderHelper.getSquadControlTooltipData

- Kind: method
- Signature: (cls, prbValidation, isInSquad)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.DefaultLobbyHeaderHelper", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "prbValidation", 
      "isInSquad"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/header/helpers/controls_helpers.py", 
    "first_line": 78, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.GrinchLobbyHeader

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_getChildComponents"
  ], 
  "bases": [
    "gui.impl.lobby.page.lobby_header.LobbyHeader"
  ]
}

### grinch.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.GrinchLobbyHeader._getChildComponents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.GrinchLobbyHeader", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "grinch/scripts/client/grinch/gui/impl/lobby/page/lobby_header.py", 
    "first_line": 8, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.GrinchLobbyHeaderHelper

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "_getDisabledFightTooltipData", 
    "_getOutSquadTooltipData", 
    "getHeaderType"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.DefaultLobbyHeaderHelper"
  ]
}

### grinch.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.GrinchLobbyHeaderHelper._getDisabledFightTooltipData

- Kind: method
- Signature: (cls, prbValidation, isInSquad)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.GrinchLobbyHeaderHelper", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "prbValidation", 
      "isInSquad"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "grinch/scripts/client/grinch/gui/Scaleform/daapi/view/lobby/header/helpers/controls_helpers.py", 
    "first_line": 17, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.GrinchLobbyHeaderHelper._getOutSquadTooltipData

- Kind: method
- Signature: (cls, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.GrinchLobbyHeaderHelper", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "_"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "grinch/scripts/client/grinch/gui/Scaleform/daapi/view/lobby/header/helpers/controls_helpers.py", 
    "first_line": 21, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.GrinchLobbyHeaderHelper.getHeaderType

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.GrinchLobbyHeaderHelper", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "grinch/scripts/client/grinch/gui/Scaleform/daapi/view/lobby/header/helpers/controls_helpers.py", 
    "first_line": 27, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.TYPE_CHECKING

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.bool"
}

### grinch.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.getGrinchFightBtnTooltipData

- Kind: function
- Signature: (result, isInSquad)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "result", 
      "isInSquad"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "grinch/scripts/client/grinch/gui/Scaleform/daapi/view/lobby/header/helpers/fight_btn_tooltips.py", 
    "first_line": 9, 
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

- grinch.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.DefaultLobbyHeaderHelper — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.DefaultLobbyHeaderHelper._getCommonFightTooltipData (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.DefaultLobbyHeaderHelper — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.DefaultLobbyHeaderHelper._getDisabledFightTooltipData (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.DefaultLobbyHeaderHelper — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.DefaultLobbyHeaderHelper._getInSquadTooltipData (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.DefaultLobbyHeaderHelper — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.DefaultLobbyHeaderHelper._getLobbyHeaderSuitableTypes (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.DefaultLobbyHeaderHelper — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.DefaultLobbyHeaderHelper._getOutSquadTooltipData (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.DefaultLobbyHeaderHelper — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.DefaultLobbyHeaderHelper.getFightControlTooltipData (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.DefaultLobbyHeaderHelper — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.DefaultLobbyHeaderHelper.getFooterType (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.DefaultLobbyHeaderHelper — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.DefaultLobbyHeaderHelper.getHeaderType (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.DefaultLobbyHeaderHelper — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.DefaultLobbyHeaderHelper.getSquadControlTooltipData (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.DefaultLobbyHeaderHelper — INHERITS → gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.ILobbyHeaderControlsHelper (Runtime class __bases__)
- grinch.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.GrinchLobbyHeaderHelper — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.GrinchLobbyHeaderHelper._getDisabledFightTooltipData (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.GrinchLobbyHeaderHelper — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.GrinchLobbyHeaderHelper._getOutSquadTooltipData (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.GrinchLobbyHeaderHelper — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.GrinchLobbyHeaderHelper.getHeaderType (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.GrinchLobbyHeaderHelper — INHERITS → gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.DefaultLobbyHeaderHelper (Runtime class __bases__)
- grinch.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.GrinchLobbyHeader — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.GrinchLobbyHeader._getChildComponents (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.GrinchLobbyHeader — INHERITS → gui.impl.lobby.page.lobby_header.LobbyHeader (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:04:44Z | runtime_introspection | Read-only REPL inventory: 19 symbols and 16 relationships.
