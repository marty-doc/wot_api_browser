# fun_random.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers runtime API

- Module: fun_random.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:03:16Z
- Symbols: 24
- Resources: 0

## Runtime symbols

### fun_random.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "DefaultLobbyHeaderHelper", 
    "FunAssetPacksMixin", 
    "FunRandomLobbyHeaderHelper", 
    "R", 
    "absolute_import", 
    "getFunRandomFightBtnTooltipData"
  ]
}

### fun_random.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.DefaultLobbyHeaderHelper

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

### fun_random.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.DefaultLobbyHeaderHelper._getCommonFightTooltipData

- Kind: method
- Signature: (cls, _, __)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.DefaultLobbyHeaderHelper", 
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

### fun_random.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.DefaultLobbyHeaderHelper._getDisabledFightTooltipData

- Kind: method
- Signature: (cls, prbValidation, isInSquad)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.DefaultLobbyHeaderHelper", 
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

### fun_random.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.DefaultLobbyHeaderHelper._getInSquadTooltipData

- Kind: method
- Signature: (cls, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.DefaultLobbyHeaderHelper", 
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

### fun_random.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.DefaultLobbyHeaderHelper._getLobbyHeaderSuitableTypes

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.DefaultLobbyHeaderHelper", 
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

### fun_random.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.DefaultLobbyHeaderHelper._getOutSquadTooltipData

- Kind: method
- Signature: (cls, prbValidation)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.DefaultLobbyHeaderHelper", 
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

### fun_random.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.DefaultLobbyHeaderHelper.getFightControlTooltipData

- Kind: method
- Signature: (cls, prbValidation, isInSquad, isFightBtnDisabled, isNavigationEnabled)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.DefaultLobbyHeaderHelper", 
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

### fun_random.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.DefaultLobbyHeaderHelper.getFooterType

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.DefaultLobbyHeaderHelper", 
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

### fun_random.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.DefaultLobbyHeaderHelper.getHeaderType

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.DefaultLobbyHeaderHelper", 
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

### fun_random.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.DefaultLobbyHeaderHelper.getSquadControlTooltipData

- Kind: method
- Signature: (cls, prbValidation, isInSquad)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.DefaultLobbyHeaderHelper", 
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

### fun_random.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.FunAssetPacksMixin

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "_funRandomCtrl", 
    "getModeAssetsConfiguration", 
    "getModeAssetsPointer", 
    "getModeDetailedUserName", 
    "getModeIconsResRoot", 
    "getModeLocalsResRoot", 
    "getModeNameKwargs", 
    "getModeUserName", 
    "getPrebattleConditionIcon"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### fun_random.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.FunAssetPacksMixin.getModeAssetsConfiguration

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.FunAssetPacksMixin", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "fun_random/scripts/client/fun_random/gui/feature/util/fun_mixins.py", 
    "first_line": 40, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.FunAssetPacksMixin.getModeAssetsPointer

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.FunAssetPacksMixin", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "fun_random/scripts/client/fun_random/gui/feature/util/fun_mixins.py", 
    "first_line": 45, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.FunAssetPacksMixin.getModeDetailedUserName

- Kind: method
- Signature: (cls, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.FunAssetPacksMixin", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16459, 
    "defaults": [], 
    "filename": "fun_random/scripts/client/fun_random/gui/feature/util/fun_mixins.py", 
    "first_line": 70, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

### fun_random.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.FunAssetPacksMixin.getModeIconsResRoot

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.FunAssetPacksMixin", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "fun_random/scripts/client/fun_random/gui/feature/util/fun_mixins.py", 
    "first_line": 50, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.FunAssetPacksMixin.getModeLocalsResRoot

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.FunAssetPacksMixin", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "fun_random/scripts/client/fun_random/gui/feature/util/fun_mixins.py", 
    "first_line": 55, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.FunAssetPacksMixin.getModeNameKwargs

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.FunAssetPacksMixin", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "fun_random/scripts/client/fun_random/gui/feature/util/fun_mixins.py", 
    "first_line": 60, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.FunAssetPacksMixin.getModeUserName

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.FunAssetPacksMixin", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "fun_random/scripts/client/fun_random/gui/feature/util/fun_mixins.py", 
    "first_line": 65, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.FunAssetPacksMixin.getPrebattleConditionIcon

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.FunAssetPacksMixin", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "fun_random/scripts/client/fun_random/gui/feature/util/fun_mixins.py", 
    "first_line": 75, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.FunRandomLobbyHeaderHelper

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "_getDisabledFightTooltipData", 
    "_getOutSquadTooltipData"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.DefaultLobbyHeaderHelper", 
    "fun_random.gui.feature.util.fun_mixins.FunAssetPacksMixin"
  ]
}

### fun_random.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.FunRandomLobbyHeaderHelper._getDisabledFightTooltipData

- Kind: method
- Signature: (cls, prbValidation, isInSquad)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.FunRandomLobbyHeaderHelper", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "prbValidation", 
      "isInSquad"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "fun_random/scripts/client/fun_random/gui/Scaleform/daapi/view/lobby/header/helpers/controls_helpers.py", 
    "first_line": 13, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.FunRandomLobbyHeaderHelper._getOutSquadTooltipData

- Kind: method
- Signature: (cls, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.FunRandomLobbyHeaderHelper", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "_"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "fun_random/scripts/client/fun_random/gui/Scaleform/daapi/view/lobby/header/helpers/controls_helpers.py", 
    "first_line": 17, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.getFunRandomFightBtnTooltipData

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/client/helpers/dependency.py", 
    "first_line": 148, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- fun_random.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.DefaultLobbyHeaderHelper — DECLARES_METHOD → fun_random.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.DefaultLobbyHeaderHelper._getCommonFightTooltipData (Runtime class dictionary)
- fun_random.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.DefaultLobbyHeaderHelper — DECLARES_METHOD → fun_random.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.DefaultLobbyHeaderHelper._getDisabledFightTooltipData (Runtime class dictionary)
- fun_random.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.DefaultLobbyHeaderHelper — DECLARES_METHOD → fun_random.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.DefaultLobbyHeaderHelper._getInSquadTooltipData (Runtime class dictionary)
- fun_random.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.DefaultLobbyHeaderHelper — DECLARES_METHOD → fun_random.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.DefaultLobbyHeaderHelper._getLobbyHeaderSuitableTypes (Runtime class dictionary)
- fun_random.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.DefaultLobbyHeaderHelper — DECLARES_METHOD → fun_random.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.DefaultLobbyHeaderHelper._getOutSquadTooltipData (Runtime class dictionary)
- fun_random.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.DefaultLobbyHeaderHelper — DECLARES_METHOD → fun_random.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.DefaultLobbyHeaderHelper.getFightControlTooltipData (Runtime class dictionary)
- fun_random.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.DefaultLobbyHeaderHelper — DECLARES_METHOD → fun_random.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.DefaultLobbyHeaderHelper.getFooterType (Runtime class dictionary)
- fun_random.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.DefaultLobbyHeaderHelper — DECLARES_METHOD → fun_random.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.DefaultLobbyHeaderHelper.getHeaderType (Runtime class dictionary)
- fun_random.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.DefaultLobbyHeaderHelper — DECLARES_METHOD → fun_random.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.DefaultLobbyHeaderHelper.getSquadControlTooltipData (Runtime class dictionary)
- fun_random.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.DefaultLobbyHeaderHelper — INHERITS → gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.ILobbyHeaderControlsHelper (Runtime class __bases__)
- fun_random.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.FunAssetPacksMixin — DECLARES_METHOD → fun_random.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.FunAssetPacksMixin.getModeAssetsConfiguration (Runtime class dictionary)
- fun_random.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.FunAssetPacksMixin — DECLARES_METHOD → fun_random.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.FunAssetPacksMixin.getModeAssetsPointer (Runtime class dictionary)
- fun_random.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.FunAssetPacksMixin — DECLARES_METHOD → fun_random.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.FunAssetPacksMixin.getModeDetailedUserName (Runtime class dictionary)
- fun_random.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.FunAssetPacksMixin — DECLARES_METHOD → fun_random.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.FunAssetPacksMixin.getModeIconsResRoot (Runtime class dictionary)
- fun_random.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.FunAssetPacksMixin — DECLARES_METHOD → fun_random.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.FunAssetPacksMixin.getModeLocalsResRoot (Runtime class dictionary)
- fun_random.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.FunAssetPacksMixin — DECLARES_METHOD → fun_random.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.FunAssetPacksMixin.getModeNameKwargs (Runtime class dictionary)
- fun_random.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.FunAssetPacksMixin — DECLARES_METHOD → fun_random.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.FunAssetPacksMixin.getModeUserName (Runtime class dictionary)
- fun_random.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.FunAssetPacksMixin — DECLARES_METHOD → fun_random.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.FunAssetPacksMixin.getPrebattleConditionIcon (Runtime class dictionary)
- fun_random.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.FunAssetPacksMixin — INHERITS → __builtin__.object (Runtime class __bases__)
- fun_random.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.FunRandomLobbyHeaderHelper — DECLARES_METHOD → fun_random.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.FunRandomLobbyHeaderHelper._getDisabledFightTooltipData (Runtime class dictionary)
- fun_random.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.FunRandomLobbyHeaderHelper — DECLARES_METHOD → fun_random.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.FunRandomLobbyHeaderHelper._getOutSquadTooltipData (Runtime class dictionary)
- fun_random.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.FunRandomLobbyHeaderHelper — INHERITS → fun_random.gui.feature.util.fun_mixins.FunAssetPacksMixin (Runtime class __bases__)
- fun_random.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.FunRandomLobbyHeaderHelper — INHERITS → gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.DefaultLobbyHeaderHelper (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:03:16Z | runtime_introspection | Read-only REPL inventory: 24 symbols and 23 relationships.
