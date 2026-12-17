# last_stand.gui.scaleform.daapi.view.meta.PostmortemPanelMeta runtime API

- Module: last_stand.gui.scaleform.daapi.view.meta.PostmortemPanelMeta
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T13:02:32Z
- Symbols: 40
- Resources: 0

## Runtime symbols

### last_stand.gui.scaleform.daapi.view.meta.PostmortemPanelMeta

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "PostmortemPanel", 
    "PostmortemPanelMeta"
  ]
}

### last_stand.gui.scaleform.daapi.view.meta.PostmortemPanelMeta.PostmortemPanel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 40, 
  "attribute_names": [
    "_PostmortemPanel__healthPercent", 
    "_PostmortemPanel__isColorBlind", 
    "_PostmortemPanel__isSimpleDeathCam", 
    "_PostmortemPanel__onKillCamStateChanged", 
    "_PostmortemPanel__onKillerDogCheat", 
    "_PostmortemPanel__onKillerDogTagSet", 
    "_PostmortemPanel__onMarkerDisplayChanged", 
    "_PostmortemPanel__onPostMortemSwitched", 
    "_PostmortemPanel__onRespawnBaseMoving", 
    "_PostmortemPanel__onSettingsChanged", 
    "_PostmortemPanel__onUsedComponentsUpdated", 
    "_PostmortemPanel__onVehicleStateUpdated", 
    "_PostmortemPanel__onVictimDogTagSet", 
    "_PostmortemPanel__playerInfo", 
    "_PostmortemPanel__setPlayerInfo", 
    "_PostmortemPanel__wasPostmortemInfoHidden", 
    "_addGameListeners", 
    "_buildDogTag", 
    "_deathAlreadySet", 
    "_deathInfoReceived", 
    "_dispose", 
    "_hasBonusCap", 
    "_isInPostmortem", 
    "_isPlayerVehicle", 
    "_makeKillerVO", 
    "_makeReasonInfo", 
    "_maxHealth", 
    "_onVehicleControlling", 
    "_populate", 
    "_preloadDTImages", 
    "_removeGameListeners", 
    "_setDeadReasonInfo", 
    "_setHealthPercent", 
    "_showOwnDeathInfo", 
    "_showPlayerInfo", 
    "_updateVehicleInfo", 
    "changeCtrlMode", 
    "onDogTagKillerInPlaySound", 
    "onDogTagKillerOutPlaySound", 
    "onVictimDogTagInPlaySound"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.postmortem_panel._SummaryPostmortemPanel"
  ]
}

### last_stand.gui.scaleform.daapi.view.meta.PostmortemPanelMeta.PostmortemPanel._PostmortemPanel__isSimpleDeathCam

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.meta.PostmortemPanelMeta.PostmortemPanel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/postmortem_panel.py", 
    "first_line": 652, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.meta.PostmortemPanelMeta.PostmortemPanel._PostmortemPanel__onKillCamStateChanged

- Kind: method
- Signature: (self, killCamState, totalSceneDuration)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.meta.PostmortemPanelMeta.PostmortemPanel", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "killCamState", 
      "totalSceneDuration"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/postmortem_panel.py", 
    "first_line": 629, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.meta.PostmortemPanelMeta.PostmortemPanel._PostmortemPanel__onKillerDogCheat

- Kind: method
- Signature: (self, deadReasonInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.meta.PostmortemPanelMeta.PostmortemPanel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "deadReasonInfo"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/postmortem_panel.py", 
    "first_line": 622, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.meta.PostmortemPanelMeta.PostmortemPanel._PostmortemPanel__onKillerDogTagSet

- Kind: method
- Signature: (self, dogTagInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.meta.PostmortemPanelMeta.PostmortemPanel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "dogTagInfo"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/postmortem_panel.py", 
    "first_line": 603, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.meta.PostmortemPanelMeta.PostmortemPanel._PostmortemPanel__onMarkerDisplayChanged

- Kind: method
- Signature: (self, markerState, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.meta.PostmortemPanelMeta.PostmortemPanel", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "markerState", 
      "ctx"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/postmortem_panel.py", 
    "first_line": 647, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.meta.PostmortemPanelMeta.PostmortemPanel._PostmortemPanel__onPostMortemSwitched

- Kind: method
- Signature: (self, noRespawnPossible, respawnAvailable)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.meta.PostmortemPanelMeta.PostmortemPanel", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "noRespawnPossible", 
      "respawnAvailable"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/postmortem_panel.py", 
    "first_line": 440, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.meta.PostmortemPanelMeta.PostmortemPanel._PostmortemPanel__onRespawnBaseMoving

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.meta.PostmortemPanelMeta.PostmortemPanel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/postmortem_panel.py", 
    "first_line": 448, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.meta.PostmortemPanelMeta.PostmortemPanel._PostmortemPanel__onSettingsChanged

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.meta.PostmortemPanelMeta.PostmortemPanel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "diff"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/postmortem_panel.py", 
    "first_line": 580, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.meta.PostmortemPanelMeta.PostmortemPanel._PostmortemPanel__onUsedComponentsUpdated

- Kind: method
- Signature: (self, usedComponents)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.meta.PostmortemPanelMeta.PostmortemPanel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "usedComponents"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/postmortem_panel.py", 
    "first_line": 625, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.meta.PostmortemPanelMeta.PostmortemPanel._PostmortemPanel__onVehicleStateUpdated

- Kind: method
- Signature: (self, state, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.meta.PostmortemPanelMeta.PostmortemPanel", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "state", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/postmortem_panel.py", 
    "first_line": 421, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.meta.PostmortemPanelMeta.PostmortemPanel._PostmortemPanel__onVictimDogTagSet

- Kind: method
- Signature: (self, dogTagInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.meta.PostmortemPanelMeta.PostmortemPanel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "dogTagInfo"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/postmortem_panel.py", 
    "first_line": 615, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.meta.PostmortemPanelMeta.PostmortemPanel._PostmortemPanel__setPlayerInfo

- Kind: method
- Signature: (self, vehicleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.meta.PostmortemPanelMeta.PostmortemPanel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicleID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/postmortem_panel.py", 
    "first_line": 408, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.meta.PostmortemPanelMeta.PostmortemPanel._addGameListeners

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.meta.PostmortemPanelMeta.PostmortemPanel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/postmortem_panel.py", 
    "first_line": 321, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.meta.PostmortemPanelMeta.PostmortemPanel._buildDogTag

- Kind: method
- Signature: (dogTag)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.meta.PostmortemPanelMeta.PostmortemPanel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "dogTag"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/postmortem_panel.py", 
    "first_line": 598, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.meta.PostmortemPanelMeta.PostmortemPanel._deathInfoReceived

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.meta.PostmortemPanelMeta.PostmortemPanel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/postmortem_panel.py", 
    "first_line": 374, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.meta.PostmortemPanelMeta.PostmortemPanel._dispose

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.meta.PostmortemPanelMeta.PostmortemPanel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/postmortem_panel.py", 
    "first_line": 315, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.meta.PostmortemPanelMeta.PostmortemPanel._hasBonusCap

- Kind: method
- Signature: (cap)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.meta.PostmortemPanelMeta.PostmortemPanel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cap"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/postmortem_panel.py", 
    "first_line": 398, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.meta.PostmortemPanelMeta.PostmortemPanel._makeKillerVO

- Kind: method
- Signature: (self, vInfoVO)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.meta.PostmortemPanelMeta.PostmortemPanel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vInfoVO"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/postmortem_panel.py", 
    "first_line": 526, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.meta.PostmortemPanelMeta.PostmortemPanel._makeReasonInfo

- Kind: method
- Signature: (self, deathInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.meta.PostmortemPanelMeta.PostmortemPanel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "deathInfo"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/postmortem_panel.py", 
    "first_line": 546, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.meta.PostmortemPanelMeta.PostmortemPanel._onVehicleControlling

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.meta.PostmortemPanelMeta.PostmortemPanel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicle"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/postmortem_panel.py", 
    "first_line": 411, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.meta.PostmortemPanelMeta.PostmortemPanel._populate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.meta.PostmortemPanelMeta.PostmortemPanel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/postmortem_panel.py", 
    "first_line": 301, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.meta.PostmortemPanelMeta.PostmortemPanel._preloadDTImages

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.meta.PostmortemPanelMeta.PostmortemPanel", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "usedDogTagsComponents", 
      "skipSameTeam"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "True"
    ], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/postmortem_panel.py", 
    "first_line": 377, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.meta.PostmortemPanelMeta.PostmortemPanel._removeGameListeners

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.meta.PostmortemPanelMeta.PostmortemPanel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/postmortem_panel.py", 
    "first_line": 352, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.meta.PostmortemPanelMeta.PostmortemPanel._setDeadReasonInfo

- Kind: method
- Signature: (self, vInfoVO, reason, showVehicle, vehLvl, vehImg, vehClass, vehName, killerUserVO)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.meta.PostmortemPanelMeta.PostmortemPanel", 
  "signature_details": {
    "arg_count": 9, 
    "argument_names": [
      "self", 
      "vInfoVO", 
      "reason", 
      "showVehicle", 
      "vehLvl", 
      "vehImg", 
      "vehClass", 
      "vehName", 
      "killerUserVO"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/postmortem_panel.py", 
    "first_line": 523, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.meta.PostmortemPanelMeta.PostmortemPanel._setHealthPercent

- Kind: method
- Signature: (self, health)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.meta.PostmortemPanelMeta.PostmortemPanel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "health"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/postmortem_panel.py", 
    "first_line": 405, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.meta.PostmortemPanelMeta.PostmortemPanel._showOwnDeathInfo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.meta.PostmortemPanelMeta.PostmortemPanel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/postmortem_panel.py", 
    "first_line": 470, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.meta.PostmortemPanelMeta.PostmortemPanel._showPlayerInfo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.meta.PostmortemPanelMeta.PostmortemPanel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/postmortem_panel.py", 
    "first_line": 568, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.meta.PostmortemPanelMeta.PostmortemPanel._updateVehicleInfo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.meta.PostmortemPanelMeta.PostmortemPanel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/postmortem_panel.py", 
    "first_line": 460, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.meta.PostmortemPanelMeta.PostmortemPanel.changeCtrlMode

- Kind: method
- Signature: (self, ctrlMode)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.meta.PostmortemPanelMeta.PostmortemPanel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "ctrlMode"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/postmortem_panel.py", 
    "first_line": 297, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.meta.PostmortemPanelMeta.PostmortemPanel.onDogTagKillerInPlaySound

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.meta.PostmortemPanelMeta.PostmortemPanel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/postmortem_panel.py", 
    "first_line": 587, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.meta.PostmortemPanelMeta.PostmortemPanel.onDogTagKillerOutPlaySound

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.meta.PostmortemPanelMeta.PostmortemPanel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/postmortem_panel.py", 
    "first_line": 591, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.meta.PostmortemPanelMeta.PostmortemPanel.onVictimDogTagInPlaySound

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.meta.PostmortemPanelMeta.PostmortemPanel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/postmortem_panel.py", 
    "first_line": 595, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.meta.PostmortemPanelMeta.PostmortemPanelMeta

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "as_setCanExitS", 
    "as_setHintDescrS", 
    "as_setHintTitleS", 
    "as_showRespawnIconS", 
    "as_showSpectatorPanelS"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.postmortem_panel.PostmortemPanel"
  ]
}

### last_stand.gui.scaleform.daapi.view.meta.PostmortemPanelMeta.PostmortemPanelMeta.as_setCanExitS

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.meta.PostmortemPanelMeta.PostmortemPanelMeta", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/scaleform/daapi/view/meta/PostmortemPanelMeta.py", 
    "first_line": 26, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.meta.PostmortemPanelMeta.PostmortemPanelMeta.as_setHintDescrS

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.meta.PostmortemPanelMeta.PostmortemPanelMeta", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/scaleform/daapi/view/meta/PostmortemPanelMeta.py", 
    "first_line": 16, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.meta.PostmortemPanelMeta.PostmortemPanelMeta.as_setHintTitleS

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.meta.PostmortemPanelMeta.PostmortemPanelMeta", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "value", 
      "isShadow"
    ], 
    "code_flags": 67, 
    "defaults": [
      "True"
    ], 
    "filename": "last_stand/scripts/client/last_stand/gui/scaleform/daapi/view/meta/PostmortemPanelMeta.py", 
    "first_line": 11, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.meta.PostmortemPanelMeta.PostmortemPanelMeta.as_showRespawnIconS

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.meta.PostmortemPanelMeta.PostmortemPanelMeta", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/scaleform/daapi/view/meta/PostmortemPanelMeta.py", 
    "first_line": 21, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.meta.PostmortemPanelMeta.PostmortemPanelMeta.as_showSpectatorPanelS

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.meta.PostmortemPanelMeta.PostmortemPanelMeta", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/scaleform/daapi/view/meta/PostmortemPanelMeta.py", 
    "first_line": 31, 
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

- last_stand.gui.scaleform.daapi.view.meta.PostmortemPanelMeta.PostmortemPanelMeta — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.meta.PostmortemPanelMeta.PostmortemPanelMeta.as_setCanExitS (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.meta.PostmortemPanelMeta.PostmortemPanelMeta — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.meta.PostmortemPanelMeta.PostmortemPanelMeta.as_setHintDescrS (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.meta.PostmortemPanelMeta.PostmortemPanelMeta — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.meta.PostmortemPanelMeta.PostmortemPanelMeta.as_setHintTitleS (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.meta.PostmortemPanelMeta.PostmortemPanelMeta — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.meta.PostmortemPanelMeta.PostmortemPanelMeta.as_showRespawnIconS (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.meta.PostmortemPanelMeta.PostmortemPanelMeta — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.meta.PostmortemPanelMeta.PostmortemPanelMeta.as_showSpectatorPanelS (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.meta.PostmortemPanelMeta.PostmortemPanelMeta — INHERITS → gui.Scaleform.daapi.view.battle.shared.postmortem_panel.PostmortemPanel (Runtime class __bases__)
- last_stand.gui.scaleform.daapi.view.meta.PostmortemPanelMeta.PostmortemPanel — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.meta.PostmortemPanelMeta.PostmortemPanel._PostmortemPanel__isSimpleDeathCam (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.meta.PostmortemPanelMeta.PostmortemPanel — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.meta.PostmortemPanelMeta.PostmortemPanel._PostmortemPanel__onKillCamStateChanged (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.meta.PostmortemPanelMeta.PostmortemPanel — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.meta.PostmortemPanelMeta.PostmortemPanel._PostmortemPanel__onKillerDogCheat (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.meta.PostmortemPanelMeta.PostmortemPanel — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.meta.PostmortemPanelMeta.PostmortemPanel._PostmortemPanel__onKillerDogTagSet (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.meta.PostmortemPanelMeta.PostmortemPanel — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.meta.PostmortemPanelMeta.PostmortemPanel._PostmortemPanel__onMarkerDisplayChanged (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.meta.PostmortemPanelMeta.PostmortemPanel — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.meta.PostmortemPanelMeta.PostmortemPanel._PostmortemPanel__onPostMortemSwitched (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.meta.PostmortemPanelMeta.PostmortemPanel — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.meta.PostmortemPanelMeta.PostmortemPanel._PostmortemPanel__onRespawnBaseMoving (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.meta.PostmortemPanelMeta.PostmortemPanel — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.meta.PostmortemPanelMeta.PostmortemPanel._PostmortemPanel__onSettingsChanged (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.meta.PostmortemPanelMeta.PostmortemPanel — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.meta.PostmortemPanelMeta.PostmortemPanel._PostmortemPanel__onUsedComponentsUpdated (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.meta.PostmortemPanelMeta.PostmortemPanel — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.meta.PostmortemPanelMeta.PostmortemPanel._PostmortemPanel__onVehicleStateUpdated (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.meta.PostmortemPanelMeta.PostmortemPanel — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.meta.PostmortemPanelMeta.PostmortemPanel._PostmortemPanel__onVictimDogTagSet (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.meta.PostmortemPanelMeta.PostmortemPanel — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.meta.PostmortemPanelMeta.PostmortemPanel._PostmortemPanel__setPlayerInfo (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.meta.PostmortemPanelMeta.PostmortemPanel — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.meta.PostmortemPanelMeta.PostmortemPanel._addGameListeners (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.meta.PostmortemPanelMeta.PostmortemPanel — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.meta.PostmortemPanelMeta.PostmortemPanel._buildDogTag (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.meta.PostmortemPanelMeta.PostmortemPanel — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.meta.PostmortemPanelMeta.PostmortemPanel._deathInfoReceived (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.meta.PostmortemPanelMeta.PostmortemPanel — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.meta.PostmortemPanelMeta.PostmortemPanel._dispose (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.meta.PostmortemPanelMeta.PostmortemPanel — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.meta.PostmortemPanelMeta.PostmortemPanel._hasBonusCap (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.meta.PostmortemPanelMeta.PostmortemPanel — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.meta.PostmortemPanelMeta.PostmortemPanel._makeKillerVO (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.meta.PostmortemPanelMeta.PostmortemPanel — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.meta.PostmortemPanelMeta.PostmortemPanel._makeReasonInfo (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.meta.PostmortemPanelMeta.PostmortemPanel — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.meta.PostmortemPanelMeta.PostmortemPanel._onVehicleControlling (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.meta.PostmortemPanelMeta.PostmortemPanel — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.meta.PostmortemPanelMeta.PostmortemPanel._populate (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.meta.PostmortemPanelMeta.PostmortemPanel — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.meta.PostmortemPanelMeta.PostmortemPanel._preloadDTImages (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.meta.PostmortemPanelMeta.PostmortemPanel — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.meta.PostmortemPanelMeta.PostmortemPanel._removeGameListeners (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.meta.PostmortemPanelMeta.PostmortemPanel — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.meta.PostmortemPanelMeta.PostmortemPanel._setDeadReasonInfo (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.meta.PostmortemPanelMeta.PostmortemPanel — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.meta.PostmortemPanelMeta.PostmortemPanel._setHealthPercent (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.meta.PostmortemPanelMeta.PostmortemPanel — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.meta.PostmortemPanelMeta.PostmortemPanel._showOwnDeathInfo (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.meta.PostmortemPanelMeta.PostmortemPanel — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.meta.PostmortemPanelMeta.PostmortemPanel._showPlayerInfo (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.meta.PostmortemPanelMeta.PostmortemPanel — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.meta.PostmortemPanelMeta.PostmortemPanel._updateVehicleInfo (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.meta.PostmortemPanelMeta.PostmortemPanel — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.meta.PostmortemPanelMeta.PostmortemPanel.changeCtrlMode (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.meta.PostmortemPanelMeta.PostmortemPanel — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.meta.PostmortemPanelMeta.PostmortemPanel.onDogTagKillerInPlaySound (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.meta.PostmortemPanelMeta.PostmortemPanel — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.meta.PostmortemPanelMeta.PostmortemPanel.onDogTagKillerOutPlaySound (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.meta.PostmortemPanelMeta.PostmortemPanel — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.meta.PostmortemPanelMeta.PostmortemPanel.onVictimDogTagInPlaySound (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.meta.PostmortemPanelMeta.PostmortemPanel — INHERITS → gui.Scaleform.daapi.view.battle.shared.postmortem_panel._SummaryPostmortemPanel (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-17T13:02:32Z | runtime_introspection | Read-only REPL inventory: 40 symbols and 39 relationships.
