# comp7_light.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers runtime API

- Module: comp7_light.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T11:59:30Z
- Symbols: 92
- Resources: 0

## Runtime symbols

### comp7_light.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "Comp7LightLobbyFooter", 
    "Comp7LightLobbyHeader", 
    "Comp7LightLobbyHeaderHelper", 
    "DefaultLobbyHeaderHelper", 
    "IComp7LightController", 
    "IPlatoonController", 
    "R", 
    "absolute_import", 
    "dependency", 
    "getComp7LightFightBtnTooltipData", 
    "int2roman", 
    "typing"
  ]
}

### comp7_light.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.Comp7LightLobbyFooter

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
    "_initChildren"
  ], 
  "bases": [
    "gui.impl.lobby.page.lobby_footer.LobbyFooter"
  ]
}

### comp7_light.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.Comp7LightLobbyFooter._initChildren

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.Comp7LightLobbyFooter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7_light/scripts/client/comp7_light/gui/impl/lobby/page/lobby_footer.py", 
    "first_line": 17, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.Comp7LightLobbyHeader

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

### comp7_light.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.Comp7LightLobbyHeader._getChildComponents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.Comp7LightLobbyHeader", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "comp7_light/scripts/client/comp7_light/gui/impl/lobby/page/lobby_header.py", 
    "first_line": 19, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.Comp7LightLobbyHeaderHelper

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_Comp7LightLobbyHeaderHelper__comp7LightController", 
    "_Comp7LightLobbyHeaderHelper__platoonController", 
    "_getDisabledFightTooltipData", 
    "_getOutSquadTooltipData", 
    "getFooterType", 
    "getHeaderType"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.DefaultLobbyHeaderHelper"
  ]
}

### comp7_light.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.Comp7LightLobbyHeaderHelper._getDisabledFightTooltipData

- Kind: method
- Signature: (cls, prbValidation, isInSquad)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.Comp7LightLobbyHeaderHelper", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "prbValidation", 
      "isInSquad"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7_light/scripts/client/comp7_light/gui/Scaleform/daapi/view/lobby/header/helpers/controls_helpers.py", 
    "first_line": 26, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.Comp7LightLobbyHeaderHelper._getOutSquadTooltipData

- Kind: method
- Signature: (cls, prbValidation)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.Comp7LightLobbyHeaderHelper", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "prbValidation"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7_light/scripts/client/comp7_light/gui/Scaleform/daapi/view/lobby/header/helpers/controls_helpers.py", 
    "first_line": 30, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.Comp7LightLobbyHeaderHelper.getFooterType

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.Comp7LightLobbyHeaderHelper", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7_light/scripts/client/comp7_light/gui/Scaleform/daapi/view/lobby/header/helpers/controls_helpers.py", 
    "first_line": 53, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.Comp7LightLobbyHeaderHelper.getHeaderType

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.Comp7LightLobbyHeaderHelper", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7_light/scripts/client/comp7_light/gui/Scaleform/daapi/view/lobby/header/helpers/controls_helpers.py", 
    "first_line": 49, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.DefaultLobbyHeaderHelper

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

### comp7_light.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.DefaultLobbyHeaderHelper._getCommonFightTooltipData

- Kind: method
- Signature: (cls, _, __)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.DefaultLobbyHeaderHelper", 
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

### comp7_light.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.DefaultLobbyHeaderHelper._getDisabledFightTooltipData

- Kind: method
- Signature: (cls, prbValidation, isInSquad)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.DefaultLobbyHeaderHelper", 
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

### comp7_light.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.DefaultLobbyHeaderHelper._getInSquadTooltipData

- Kind: method
- Signature: (cls, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.DefaultLobbyHeaderHelper", 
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

### comp7_light.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.DefaultLobbyHeaderHelper._getLobbyHeaderSuitableTypes

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.DefaultLobbyHeaderHelper", 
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

### comp7_light.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.DefaultLobbyHeaderHelper._getOutSquadTooltipData

- Kind: method
- Signature: (cls, prbValidation)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.DefaultLobbyHeaderHelper", 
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

### comp7_light.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.DefaultLobbyHeaderHelper.getFightControlTooltipData

- Kind: method
- Signature: (cls, prbValidation, isInSquad, isFightBtnDisabled, isNavigationEnabled)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.DefaultLobbyHeaderHelper", 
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

### comp7_light.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.DefaultLobbyHeaderHelper.getFooterType

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.DefaultLobbyHeaderHelper", 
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

### comp7_light.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.DefaultLobbyHeaderHelper.getHeaderType

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.DefaultLobbyHeaderHelper", 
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

### comp7_light.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.DefaultLobbyHeaderHelper.getSquadControlTooltipData

- Kind: method
- Signature: (cls, prbValidation, isInSquad)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.DefaultLobbyHeaderHelper", 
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

### comp7_light.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IComp7LightController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 23, 
  "attribute_names": [
    "battleModifiers", 
    "getCurrentSeason", 
    "getEquipmentStartLevel", 
    "getPoiEquipmentOverrides", 
    "getPreannouncedSeason", 
    "getRoleEquipment", 
    "getRoleEquipmentKey", 
    "getRoleEquipmentOverrides", 
    "hasSuitableVehicles", 
    "isAvailable", 
    "isBanned", 
    "isBattleModifiersAvailable", 
    "isEnabled", 
    "isFrozen", 
    "isModePrbActive", 
    "isOffline", 
    "isProgressionActive", 
    "isSuitableVehicle", 
    "onModeConfigChanged", 
    "onStatusTick", 
    "onStatusUpdated", 
    "vehicleIsAvailableForBuy", 
    "vehicleIsAvailableForRestore"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController", 
    "skeletons.gui.game_control.ISeasonProvider"
  ]
}

### comp7_light.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IComp7LightController.battleModifiers

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_light.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IComp7LightController"
}

### comp7_light.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IComp7LightController.getCurrentSeason

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IComp7LightController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "now", 
      "includePreannounced"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      "False"
    ], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4519, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IComp7LightController.getEquipmentStartLevel

- Kind: method
- Signature: (self, roleName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IComp7LightController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "roleName"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4501, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IComp7LightController.getPoiEquipmentOverrides

- Kind: method
- Signature: (self, poiName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IComp7LightController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "poiName"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4513, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IComp7LightController.getPreannouncedSeason

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IComp7LightController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4485, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IComp7LightController.getRoleEquipment

- Kind: method
- Signature: (self, roleName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IComp7LightController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "roleName"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4495, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IComp7LightController.getRoleEquipmentKey

- Kind: method
- Signature: (self, vehType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IComp7LightController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehType"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4489, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IComp7LightController.getRoleEquipmentOverrides

- Kind: method
- Signature: (self, roleName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IComp7LightController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "roleName"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4507, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IComp7LightController.hasSuitableVehicles

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IComp7LightController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4455, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IComp7LightController.isAvailable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IComp7LightController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4442, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IComp7LightController.isBanned

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_light.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IComp7LightController"
}

### comp7_light.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IComp7LightController.isBattleModifiersAvailable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IComp7LightController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4526, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IComp7LightController.isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IComp7LightController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4430, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IComp7LightController.isFrozen

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IComp7LightController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4436, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IComp7LightController.isModePrbActive

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IComp7LightController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4461, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IComp7LightController.isOffline

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_light.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IComp7LightController"
}

### comp7_light.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IComp7LightController.isProgressionActive

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IComp7LightController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4467, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IComp7LightController.isSuitableVehicle

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IComp7LightController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicle"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4448, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IComp7LightController.vehicleIsAvailableForBuy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IComp7LightController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4473, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IComp7LightController.vehicleIsAvailableForRestore

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IComp7LightController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4479, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IPlatoonController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 56, 
  "attribute_names": [
    "buildExtendedSquadInfoVo", 
    "canSelectSquadSize", 
    "canStartSearch", 
    "cancelSearch", 
    "createPlatoon", 
    "destroyUI", 
    "evaluateVisibility", 
    "getAllowedTankLevels", 
    "getChannelController", 
    "getCurrentSearchFlags", 
    "getExpandedSearchFlags", 
    "getFunctionalState", 
    "getMaxSlotCount", 
    "getPermissions", 
    "getPlatoonSlotsData", 
    "getPlayerInfo", 
    "getPopoverParams", 
    "getPrbEntity", 
    "getPrbEntityType", 
    "getQueueType", 
    "getSquadManStates", 
    "getUserSearchFlags", 
    "hasFreeSlot", 
    "hasSearchSupport", 
    "hasSelectorPopover", 
    "hasVehiclesForSearch", 
    "hasWelcomeWindow", 
    "isAnyPlatoonUIShown", 
    "isInCoolDown", 
    "isInPlatoon", 
    "isInQueue", 
    "isInSearch", 
    "isPlayerRoleAutoSearch", 
    "isSearchingForPlayersEnabled", 
    "isTankLevelPreferenceEnabled", 
    "isUnitWithPremium", 
    "isVOIPEnabled", 
    "leavePlatoon", 
    "onAutoSearchCooldownChanged", 
    "onAvailableTiersForSearchChanged", 
    "onChannelControllerChanged", 
    "onFilterUpdate", 
    "onMembersUpdate", 
    "onPlatoonTankRemove", 
    "onPlatoonTankUpdated", 
    "onPlatoonTankVisualizationChanged", 
    "orderSlotsBasedOnDisplaySlotsIndices", 
    "processPlatoonActions", 
    "registerPlatoonTank", 
    "requestPlayerQueueInfo", 
    "resetUnitTierFilter", 
    "saveUserSearchFlags", 
    "setPlatoonPopoverPosition", 
    "setPopoverParams", 
    "startSearch", 
    "togglePlayerReadyAction"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

### comp7_light.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IPlatoonController.buildExtendedSquadInfoVo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IPlatoonController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 648, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IPlatoonController.canSelectSquadSize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IPlatoonController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 733, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IPlatoonController.canStartSearch

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IPlatoonController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 702, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IPlatoonController.cancelSearch

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IPlatoonController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 757, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IPlatoonController.createPlatoon

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IPlatoonController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "startAutoSearchOnUnitJoin"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 666, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IPlatoonController.destroyUI

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IPlatoonController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "hideOnly"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 711, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IPlatoonController.evaluateVisibility

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IPlatoonController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "toggleUI"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 663, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IPlatoonController.getAllowedTankLevels

- Kind: method
- Signature: (self, prebattleType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IPlatoonController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "prebattleType"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 693, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IPlatoonController.getChannelController

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IPlatoonController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 727, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IPlatoonController.getCurrentSearchFlags

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IPlatoonController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 654, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IPlatoonController.getExpandedSearchFlags

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IPlatoonController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 714, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IPlatoonController.getFunctionalState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IPlatoonController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 775, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IPlatoonController.getMaxSlotCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IPlatoonController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 751, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IPlatoonController.getPermissions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IPlatoonController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 766, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IPlatoonController.getPlatoonSlotsData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IPlatoonController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 745, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IPlatoonController.getPlayerInfo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IPlatoonController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 754, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IPlatoonController.getPopoverParams

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IPlatoonController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 791, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IPlatoonController.getPrbEntity

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IPlatoonController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 705, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IPlatoonController.getPrbEntityType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IPlatoonController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 769, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IPlatoonController.getQueueType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IPlatoonController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 708, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IPlatoonController.getSquadManStates

- Kind: method
- Signature: (self, player, role)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IPlatoonController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "player", 
      "role"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 782, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IPlatoonController.getUserSearchFlags

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IPlatoonController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 651, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IPlatoonController.hasFreeSlot

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IPlatoonController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 748, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IPlatoonController.hasSearchSupport

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IPlatoonController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 739, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IPlatoonController.hasSelectorPopover

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IPlatoonController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 736, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IPlatoonController.hasVehiclesForSearch

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IPlatoonController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "tierLevel"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 778, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IPlatoonController.hasWelcomeWindow

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IPlatoonController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 742, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IPlatoonController.isAnyPlatoonUIShown

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IPlatoonController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 675, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IPlatoonController.isInCoolDown

- Kind: method
- Signature: (self, requestType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IPlatoonController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "requestType"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 699, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IPlatoonController.isInPlatoon

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IPlatoonController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 684, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IPlatoonController.isInQueue

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IPlatoonController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 681, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IPlatoonController.isInSearch

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IPlatoonController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 678, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IPlatoonController.isPlayerRoleAutoSearch

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IPlatoonController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 672, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IPlatoonController.isSearchingForPlayersEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IPlatoonController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 687, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IPlatoonController.isTankLevelPreferenceEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IPlatoonController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 690, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IPlatoonController.isUnitWithPremium

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IPlatoonController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 772, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IPlatoonController.isVOIPEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IPlatoonController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 696, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IPlatoonController.leavePlatoon

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IPlatoonController", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "isExit", 
      "ignoreConfirmation", 
      "parent"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "True", 
      "False", 
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 669, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IPlatoonController.orderSlotsBasedOnDisplaySlotsIndices

- Kind: method
- Signature: (self, slots)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IPlatoonController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "slots"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 785, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IPlatoonController.processPlatoonActions

- Kind: method
- Signature: (self, mapID, entity, currentVehicle, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IPlatoonController", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "mapID", 
      "entity", 
      "currentVehicle", 
      "callback"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 788, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IPlatoonController.registerPlatoonTank

- Kind: method
- Signature: (self, platoonTank)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IPlatoonController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "platoonTank"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 763, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IPlatoonController.requestPlayerQueueInfo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IPlatoonController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 730, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IPlatoonController.resetUnitTierFilter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IPlatoonController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 660, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IPlatoonController.saveUserSearchFlags

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IPlatoonController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 657, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IPlatoonController.setPlatoonPopoverPosition

- Kind: method
- Signature: (self, xPopoverOffset)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IPlatoonController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "xPopoverOffset"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 721, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IPlatoonController.setPopoverParams

- Kind: method
- Signature: (self, params)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IPlatoonController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "params"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 794, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IPlatoonController.startSearch

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IPlatoonController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 760, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IPlatoonController.togglePlayerReadyAction

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IPlatoonController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "skipAmmocheck", 
      "callback"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False", 
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 724, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.getComp7LightFightBtnTooltipData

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

### comp7_light.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.int2roman

- Kind: function
- Signature: (number)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "number"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/__init__.py", 
    "first_line": 105, 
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

- comp7_light.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.Comp7LightLobbyFooter — DECLARES_METHOD → comp7_light.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.Comp7LightLobbyFooter._initChildren (Runtime class dictionary)
- comp7_light.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.Comp7LightLobbyFooter — INHERITS → gui.impl.lobby.page.lobby_footer.LobbyFooter (Runtime class __bases__)
- comp7_light.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.Comp7LightLobbyHeaderHelper — DECLARES_METHOD → comp7_light.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.Comp7LightLobbyHeaderHelper._getDisabledFightTooltipData (Runtime class dictionary)
- comp7_light.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.Comp7LightLobbyHeaderHelper — DECLARES_METHOD → comp7_light.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.Comp7LightLobbyHeaderHelper._getOutSquadTooltipData (Runtime class dictionary)
- comp7_light.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.Comp7LightLobbyHeaderHelper — DECLARES_METHOD → comp7_light.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.Comp7LightLobbyHeaderHelper.getFooterType (Runtime class dictionary)
- comp7_light.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.Comp7LightLobbyHeaderHelper — DECLARES_METHOD → comp7_light.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.Comp7LightLobbyHeaderHelper.getHeaderType (Runtime class dictionary)
- comp7_light.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.Comp7LightLobbyHeaderHelper — INHERITS → gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.DefaultLobbyHeaderHelper (Runtime class __bases__)
- comp7_light.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.Comp7LightLobbyHeader — DECLARES_METHOD → comp7_light.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.Comp7LightLobbyHeader._getChildComponents (Runtime class dictionary)
- comp7_light.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.Comp7LightLobbyHeader — INHERITS → gui.impl.lobby.page.lobby_header.LobbyHeader (Runtime class __bases__)
- comp7_light.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.DefaultLobbyHeaderHelper — DECLARES_METHOD → comp7_light.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.DefaultLobbyHeaderHelper._getCommonFightTooltipData (Runtime class dictionary)
- comp7_light.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.DefaultLobbyHeaderHelper — DECLARES_METHOD → comp7_light.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.DefaultLobbyHeaderHelper._getDisabledFightTooltipData (Runtime class dictionary)
- comp7_light.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.DefaultLobbyHeaderHelper — DECLARES_METHOD → comp7_light.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.DefaultLobbyHeaderHelper._getInSquadTooltipData (Runtime class dictionary)
- comp7_light.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.DefaultLobbyHeaderHelper — DECLARES_METHOD → comp7_light.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.DefaultLobbyHeaderHelper._getLobbyHeaderSuitableTypes (Runtime class dictionary)
- comp7_light.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.DefaultLobbyHeaderHelper — DECLARES_METHOD → comp7_light.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.DefaultLobbyHeaderHelper._getOutSquadTooltipData (Runtime class dictionary)
- comp7_light.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.DefaultLobbyHeaderHelper — DECLARES_METHOD → comp7_light.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.DefaultLobbyHeaderHelper.getFightControlTooltipData (Runtime class dictionary)
- comp7_light.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.DefaultLobbyHeaderHelper — DECLARES_METHOD → comp7_light.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.DefaultLobbyHeaderHelper.getFooterType (Runtime class dictionary)
- comp7_light.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.DefaultLobbyHeaderHelper — DECLARES_METHOD → comp7_light.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.DefaultLobbyHeaderHelper.getHeaderType (Runtime class dictionary)
- comp7_light.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.DefaultLobbyHeaderHelper — DECLARES_METHOD → comp7_light.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.DefaultLobbyHeaderHelper.getSquadControlTooltipData (Runtime class dictionary)
- comp7_light.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.DefaultLobbyHeaderHelper — INHERITS → gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.ILobbyHeaderControlsHelper (Runtime class __bases__)
- comp7_light.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IComp7LightController — DECLARES_METHOD → comp7_light.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IComp7LightController.getCurrentSeason (Runtime class dictionary)
- comp7_light.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IComp7LightController — DECLARES_METHOD → comp7_light.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IComp7LightController.getEquipmentStartLevel (Runtime class dictionary)
- comp7_light.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IComp7LightController — DECLARES_METHOD → comp7_light.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IComp7LightController.getPoiEquipmentOverrides (Runtime class dictionary)
- comp7_light.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IComp7LightController — DECLARES_METHOD → comp7_light.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IComp7LightController.getPreannouncedSeason (Runtime class dictionary)
- comp7_light.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IComp7LightController — DECLARES_METHOD → comp7_light.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IComp7LightController.getRoleEquipment (Runtime class dictionary)
- comp7_light.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IComp7LightController — DECLARES_METHOD → comp7_light.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IComp7LightController.getRoleEquipmentKey (Runtime class dictionary)
- comp7_light.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IComp7LightController — DECLARES_METHOD → comp7_light.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IComp7LightController.getRoleEquipmentOverrides (Runtime class dictionary)
- comp7_light.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IComp7LightController — DECLARES_METHOD → comp7_light.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IComp7LightController.hasSuitableVehicles (Runtime class dictionary)
- comp7_light.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IComp7LightController — DECLARES_METHOD → comp7_light.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IComp7LightController.isAvailable (Runtime class dictionary)
- comp7_light.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IComp7LightController — DECLARES_METHOD → comp7_light.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IComp7LightController.isBattleModifiersAvailable (Runtime class dictionary)
- comp7_light.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IComp7LightController — DECLARES_METHOD → comp7_light.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IComp7LightController.isEnabled (Runtime class dictionary)
- comp7_light.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IComp7LightController — DECLARES_METHOD → comp7_light.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IComp7LightController.isFrozen (Runtime class dictionary)
- comp7_light.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IComp7LightController — DECLARES_METHOD → comp7_light.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IComp7LightController.isModePrbActive (Runtime class dictionary)
- comp7_light.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IComp7LightController — DECLARES_METHOD → comp7_light.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IComp7LightController.isProgressionActive (Runtime class dictionary)
- comp7_light.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IComp7LightController — DECLARES_METHOD → comp7_light.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IComp7LightController.isSuitableVehicle (Runtime class dictionary)
- comp7_light.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IComp7LightController — DECLARES_METHOD → comp7_light.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IComp7LightController.vehicleIsAvailableForBuy (Runtime class dictionary)
- comp7_light.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IComp7LightController — DECLARES_METHOD → comp7_light.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IComp7LightController.vehicleIsAvailableForRestore (Runtime class dictionary)
- comp7_light.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IComp7LightController — DECLARES_PROPERTY → comp7_light.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IComp7LightController.battleModifiers (Runtime property descriptor)
- comp7_light.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IComp7LightController — DECLARES_PROPERTY → comp7_light.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IComp7LightController.isBanned (Runtime property descriptor)
- comp7_light.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IComp7LightController — DECLARES_PROPERTY → comp7_light.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IComp7LightController.isOffline (Runtime property descriptor)
- comp7_light.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IComp7LightController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- comp7_light.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IComp7LightController — INHERITS → skeletons.gui.game_control.ISeasonProvider (Runtime class __bases__)
- comp7_light.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IPlatoonController — DECLARES_METHOD → comp7_light.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IPlatoonController.buildExtendedSquadInfoVo (Runtime class dictionary)
- comp7_light.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IPlatoonController — DECLARES_METHOD → comp7_light.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IPlatoonController.canSelectSquadSize (Runtime class dictionary)
- comp7_light.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IPlatoonController — DECLARES_METHOD → comp7_light.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IPlatoonController.canStartSearch (Runtime class dictionary)
- comp7_light.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IPlatoonController — DECLARES_METHOD → comp7_light.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IPlatoonController.cancelSearch (Runtime class dictionary)
- comp7_light.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IPlatoonController — DECLARES_METHOD → comp7_light.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IPlatoonController.createPlatoon (Runtime class dictionary)
- comp7_light.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IPlatoonController — DECLARES_METHOD → comp7_light.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IPlatoonController.destroyUI (Runtime class dictionary)
- comp7_light.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IPlatoonController — DECLARES_METHOD → comp7_light.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IPlatoonController.evaluateVisibility (Runtime class dictionary)
- comp7_light.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IPlatoonController — DECLARES_METHOD → comp7_light.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IPlatoonController.getAllowedTankLevels (Runtime class dictionary)
- comp7_light.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IPlatoonController — DECLARES_METHOD → comp7_light.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IPlatoonController.getChannelController (Runtime class dictionary)
- comp7_light.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IPlatoonController — DECLARES_METHOD → comp7_light.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IPlatoonController.getCurrentSearchFlags (Runtime class dictionary)
- comp7_light.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IPlatoonController — DECLARES_METHOD → comp7_light.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IPlatoonController.getExpandedSearchFlags (Runtime class dictionary)
- comp7_light.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IPlatoonController — DECLARES_METHOD → comp7_light.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IPlatoonController.getFunctionalState (Runtime class dictionary)
- comp7_light.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IPlatoonController — DECLARES_METHOD → comp7_light.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IPlatoonController.getMaxSlotCount (Runtime class dictionary)
- comp7_light.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IPlatoonController — DECLARES_METHOD → comp7_light.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IPlatoonController.getPermissions (Runtime class dictionary)
- comp7_light.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IPlatoonController — DECLARES_METHOD → comp7_light.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IPlatoonController.getPlatoonSlotsData (Runtime class dictionary)
- comp7_light.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IPlatoonController — DECLARES_METHOD → comp7_light.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IPlatoonController.getPlayerInfo (Runtime class dictionary)
- comp7_light.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IPlatoonController — DECLARES_METHOD → comp7_light.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IPlatoonController.getPopoverParams (Runtime class dictionary)
- comp7_light.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IPlatoonController — DECLARES_METHOD → comp7_light.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IPlatoonController.getPrbEntity (Runtime class dictionary)
- comp7_light.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IPlatoonController — DECLARES_METHOD → comp7_light.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IPlatoonController.getPrbEntityType (Runtime class dictionary)
- comp7_light.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IPlatoonController — DECLARES_METHOD → comp7_light.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IPlatoonController.getQueueType (Runtime class dictionary)
- comp7_light.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IPlatoonController — DECLARES_METHOD → comp7_light.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IPlatoonController.getSquadManStates (Runtime class dictionary)
- comp7_light.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IPlatoonController — DECLARES_METHOD → comp7_light.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IPlatoonController.getUserSearchFlags (Runtime class dictionary)
- comp7_light.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IPlatoonController — DECLARES_METHOD → comp7_light.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IPlatoonController.hasFreeSlot (Runtime class dictionary)
- comp7_light.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IPlatoonController — DECLARES_METHOD → comp7_light.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IPlatoonController.hasSearchSupport (Runtime class dictionary)
- comp7_light.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IPlatoonController — DECLARES_METHOD → comp7_light.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IPlatoonController.hasSelectorPopover (Runtime class dictionary)
- comp7_light.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IPlatoonController — DECLARES_METHOD → comp7_light.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IPlatoonController.hasVehiclesForSearch (Runtime class dictionary)
- comp7_light.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IPlatoonController — DECLARES_METHOD → comp7_light.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IPlatoonController.hasWelcomeWindow (Runtime class dictionary)
- comp7_light.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IPlatoonController — DECLARES_METHOD → comp7_light.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IPlatoonController.isAnyPlatoonUIShown (Runtime class dictionary)
- comp7_light.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IPlatoonController — DECLARES_METHOD → comp7_light.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IPlatoonController.isInCoolDown (Runtime class dictionary)
- comp7_light.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IPlatoonController — DECLARES_METHOD → comp7_light.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IPlatoonController.isInPlatoon (Runtime class dictionary)
- comp7_light.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IPlatoonController — DECLARES_METHOD → comp7_light.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IPlatoonController.isInQueue (Runtime class dictionary)
- comp7_light.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IPlatoonController — DECLARES_METHOD → comp7_light.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IPlatoonController.isInSearch (Runtime class dictionary)
- comp7_light.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IPlatoonController — DECLARES_METHOD → comp7_light.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IPlatoonController.isPlayerRoleAutoSearch (Runtime class dictionary)
- comp7_light.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IPlatoonController — DECLARES_METHOD → comp7_light.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IPlatoonController.isSearchingForPlayersEnabled (Runtime class dictionary)
- comp7_light.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IPlatoonController — DECLARES_METHOD → comp7_light.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IPlatoonController.isTankLevelPreferenceEnabled (Runtime class dictionary)
- comp7_light.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IPlatoonController — DECLARES_METHOD → comp7_light.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IPlatoonController.isUnitWithPremium (Runtime class dictionary)
- comp7_light.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IPlatoonController — DECLARES_METHOD → comp7_light.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IPlatoonController.isVOIPEnabled (Runtime class dictionary)
- comp7_light.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IPlatoonController — DECLARES_METHOD → comp7_light.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IPlatoonController.leavePlatoon (Runtime class dictionary)
- comp7_light.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IPlatoonController — DECLARES_METHOD → comp7_light.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IPlatoonController.orderSlotsBasedOnDisplaySlotsIndices (Runtime class dictionary)
- comp7_light.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IPlatoonController — DECLARES_METHOD → comp7_light.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IPlatoonController.processPlatoonActions (Runtime class dictionary)
- comp7_light.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IPlatoonController — DECLARES_METHOD → comp7_light.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IPlatoonController.registerPlatoonTank (Runtime class dictionary)
- comp7_light.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IPlatoonController — DECLARES_METHOD → comp7_light.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IPlatoonController.requestPlayerQueueInfo (Runtime class dictionary)
- comp7_light.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IPlatoonController — DECLARES_METHOD → comp7_light.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IPlatoonController.resetUnitTierFilter (Runtime class dictionary)
- comp7_light.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IPlatoonController — DECLARES_METHOD → comp7_light.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IPlatoonController.saveUserSearchFlags (Runtime class dictionary)
- comp7_light.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IPlatoonController — DECLARES_METHOD → comp7_light.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IPlatoonController.setPlatoonPopoverPosition (Runtime class dictionary)
- comp7_light.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IPlatoonController — DECLARES_METHOD → comp7_light.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IPlatoonController.setPopoverParams (Runtime class dictionary)
- comp7_light.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IPlatoonController — DECLARES_METHOD → comp7_light.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IPlatoonController.startSearch (Runtime class dictionary)
- comp7_light.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IPlatoonController — DECLARES_METHOD → comp7_light.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IPlatoonController.togglePlayerReadyAction (Runtime class dictionary)
- comp7_light.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.IPlatoonController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- comp7_light.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers — IMPORTS → helpers.dependency (Runtime module namespace reference)
- comp7_light.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T11:59:30Z | runtime_introspection | Read-only REPL inventory: 92 symbols and 92 relationships.
