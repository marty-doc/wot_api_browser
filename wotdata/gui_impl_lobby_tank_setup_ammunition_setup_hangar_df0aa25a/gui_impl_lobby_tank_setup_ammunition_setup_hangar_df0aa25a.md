# gui.impl.lobby.tank_setup.ammunition_setup.hangar runtime API

- Module: gui.impl.lobby.tank_setup.ammunition_setup.hangar
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:23:26Z
- Symbols: 117
- Resources: 0

## Runtime symbols

### gui.impl.lobby.tank_setup.ammunition_setup.hangar

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
  "attribute_names": [
    "BaseHangarAmmunitionSetupView", 
    "HangarAmmunitionPanel", 
    "HangarAmmunitionSetupView", 
    "HangarMainTankSetupView", 
    "HangarTankSetupBuilder", 
    "IGlobalListener", 
    "IWotPlusController", 
    "OptionalDevicesAssistantView", 
    "QUEUE_TYPE", 
    "_logger", 
    "dependency", 
    "g_currentVehicle", 
    "logging"
  ]
}

### gui.impl.lobby.tank_setup.ammunition_setup.hangar.BaseHangarAmmunitionSetupView

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 48, 
  "attribute_names": [
    "_BaseHangarAmmunitionSetupView__blur", 
    "_BaseHangarAmmunitionSetupView__closeConfirmatorHelper", 
    "_BaseHangarAmmunitionSetupView__createCopyVehicle", 
    "_BaseHangarAmmunitionSetupView__moneyCache", 
    "_BaseHangarAmmunitionSetupView__onAnimationEnd", 
    "_BaseHangarAmmunitionSetupView__onCloseView", 
    "_BaseHangarAmmunitionSetupView__onDragDropSwap", 
    "_BaseHangarAmmunitionSetupView__onResized", 
    "_BaseHangarAmmunitionSetupView__onSpecializationSelect", 
    "_BaseHangarAmmunitionSetupView__onViewRendered", 
    "_BaseHangarAmmunitionSetupView__updateTTC", 
    "_VIEW_FLAG", 
    "_VIEW_MODEL", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_addListeners", 
    "_closeConfirmator", 
    "_closeWindow", 
    "_createAmmunitionPanel", 
    "_createBlur", 
    "_createMainTankSetup", 
    "_createVehicleItem", 
    "_finalize", 
    "_getBackportContextMenuData", 
    "_getBackportTooltipData", 
    "_getEquipmentsPairs", 
    "_initialize", 
    "_isClosed", 
    "_lobbyContext", 
    "_onAcceptComplete", 
    "_onClose", 
    "_onLoading", 
    "_onSyncCompleted", 
    "_previousSectionName", 
    "_recreateVehicleItem", 
    "_recreateVehicleSetups", 
    "_removeListeners", 
    "_updateAmmunitionPanel", 
    "createToolTipContent", 
    "getSelectedSetup", 
    "getVehicleItem", 
    "onAnimationEnd", 
    "onClose", 
    "prbDispatcher", 
    "sendSlotAction", 
    "setLastSlotAction"
  ], 
  "bases": [
    "gui.impl.lobby.tank_setup.ammunition_setup.base.BaseAmmunitionSetupView"
  ]
}

### gui.impl.lobby.tank_setup.ammunition_setup.hangar.BaseHangarAmmunitionSetupView._BaseHangarAmmunitionSetupView__createCopyVehicle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_setup.hangar.BaseHangarAmmunitionSetupView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/tank_setup/ammunition_setup/base_hangar.py", 
    "first_line": 288, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.ammunition_setup.hangar.BaseHangarAmmunitionSetupView._BaseHangarAmmunitionSetupView__onAnimationEnd

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_setup.hangar.BaseHangarAmmunitionSetupView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/tank_setup/ammunition_setup/base_hangar.py", 
    "first_line": 311, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.ammunition_setup.hangar.BaseHangarAmmunitionSetupView._BaseHangarAmmunitionSetupView__onCloseView

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_setup.hangar.BaseHangarAmmunitionSetupView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/tank_setup/ammunition_setup/base_hangar.py", 
    "first_line": 303, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.ammunition_setup.hangar.BaseHangarAmmunitionSetupView._BaseHangarAmmunitionSetupView__onDragDropSwap

- Kind: method
- Signature: (self, args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_setup.hangar.BaseHangarAmmunitionSetupView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "args"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/tank_setup/ammunition_setup/base_hangar.py", 
    "first_line": 331, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.ammunition_setup.hangar.BaseHangarAmmunitionSetupView._BaseHangarAmmunitionSetupView__onResized

- Kind: method
- Signature: (self, args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_setup.hangar.BaseHangarAmmunitionSetupView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "args"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/tank_setup/ammunition_setup/base_hangar.py", 
    "first_line": 295, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.ammunition_setup.hangar.BaseHangarAmmunitionSetupView._BaseHangarAmmunitionSetupView__onSpecializationSelect

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_setup.hangar.BaseHangarAmmunitionSetupView", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/client_common/adisp.py", 
    "first_line": 173, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.impl.lobby.tank_setup.ammunition_setup.hangar.BaseHangarAmmunitionSetupView._BaseHangarAmmunitionSetupView__onViewRendered

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_setup.hangar.BaseHangarAmmunitionSetupView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/tank_setup/ammunition_setup/base_hangar.py", 
    "first_line": 307, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.ammunition_setup.hangar.BaseHangarAmmunitionSetupView._BaseHangarAmmunitionSetupView__updateTTC

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_setup.hangar.BaseHangarAmmunitionSetupView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "sectionName"
    ], 
    "code_flags": 67, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/impl/lobby/tank_setup/ammunition_setup/base_hangar.py", 
    "first_line": 271, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.ammunition_setup.hangar.BaseHangarAmmunitionSetupView._addListeners

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_setup.hangar.BaseHangarAmmunitionSetupView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/tank_setup/ammunition_setup/base_hangar.py", 
    "first_line": 221, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.ammunition_setup.hangar.BaseHangarAmmunitionSetupView._closeConfirmator

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_setup.hangar.BaseHangarAmmunitionSetupView", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 24607, 
    "defaults": [], 
    "filename": "scripts/common/wg_async.py", 
    "first_line": 69, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.impl.lobby.tank_setup.ammunition_setup.hangar.BaseHangarAmmunitionSetupView._closeWindow

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_setup.hangar.BaseHangarAmmunitionSetupView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/tank_setup/ammunition_setup/base_hangar.py", 
    "first_line": 393, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.ammunition_setup.hangar.BaseHangarAmmunitionSetupView._createAmmunitionPanel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_setup.hangar.BaseHangarAmmunitionSetupView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/tank_setup/ammunition_setup/base_hangar.py", 
    "first_line": 195, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.ammunition_setup.hangar.BaseHangarAmmunitionSetupView._createBlur

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_setup.hangar.BaseHangarAmmunitionSetupView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/tank_setup/ammunition_setup/base_hangar.py", 
    "first_line": 79, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.ammunition_setup.hangar.BaseHangarAmmunitionSetupView._createMainTankSetup

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_setup.hangar.BaseHangarAmmunitionSetupView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/tank_setup/ammunition_setup/base_hangar.py", 
    "first_line": 192, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.ammunition_setup.hangar.BaseHangarAmmunitionSetupView._createVehicleItem

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_setup.hangar.BaseHangarAmmunitionSetupView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/tank_setup/ammunition_setup/base_hangar.py", 
    "first_line": 150, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.ammunition_setup.hangar.BaseHangarAmmunitionSetupView._finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_setup.hangar.BaseHangarAmmunitionSetupView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/tank_setup/ammunition_setup/base_hangar.py", 
    "first_line": 207, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.ammunition_setup.hangar.BaseHangarAmmunitionSetupView._getBackportContextMenuData

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_setup.hangar.BaseHangarAmmunitionSetupView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/tank_setup/ammunition_setup/base_hangar.py", 
    "first_line": 147, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.ammunition_setup.hangar.BaseHangarAmmunitionSetupView._getBackportTooltipData

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_setup.hangar.BaseHangarAmmunitionSetupView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/tank_setup/ammunition_setup/base_hangar.py", 
    "first_line": 136, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.ammunition_setup.hangar.BaseHangarAmmunitionSetupView._getEquipmentsPairs

- Kind: method
- Signature: (self, groupID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_setup.hangar.BaseHangarAmmunitionSetupView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "groupID"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/tank_setup/ammunition_setup/base_hangar.py", 
    "first_line": 173, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.ammunition_setup.hangar.BaseHangarAmmunitionSetupView._initialize

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_setup.hangar.BaseHangarAmmunitionSetupView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 79, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/tank_setup/ammunition_setup/base_hangar.py", 
    "first_line": 202, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.impl.lobby.tank_setup.ammunition_setup.hangar.BaseHangarAmmunitionSetupView._onAcceptComplete

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_setup.hangar.BaseHangarAmmunitionSetupView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/tank_setup/ammunition_setup/base_hangar.py", 
    "first_line": 328, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.ammunition_setup.hangar.BaseHangarAmmunitionSetupView._onClose

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_setup.hangar.BaseHangarAmmunitionSetupView", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 24607, 
    "defaults": [], 
    "filename": "scripts/common/wg_async.py", 
    "first_line": 69, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.impl.lobby.tank_setup.ammunition_setup.hangar.BaseHangarAmmunitionSetupView._onLoading

- Kind: method
- Signature: (self, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_setup.hangar.BaseHangarAmmunitionSetupView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 75, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/tank_setup/ammunition_setup/base_hangar.py", 
    "first_line": 198, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

### gui.impl.lobby.tank_setup.ammunition_setup.hangar.BaseHangarAmmunitionSetupView._onSyncCompleted

- Kind: method
- Signature: (self, _, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_setup.hangar.BaseHangarAmmunitionSetupView", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "_", 
      "diff"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/tank_setup/ammunition_setup/base_hangar.py", 
    "first_line": 342, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.ammunition_setup.hangar.BaseHangarAmmunitionSetupView._recreateVehicleItem

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_setup.hangar.BaseHangarAmmunitionSetupView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/tank_setup/ammunition_setup/base_hangar.py", 
    "first_line": 155, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.ammunition_setup.hangar.BaseHangarAmmunitionSetupView._recreateVehicleSetups

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_setup.hangar.BaseHangarAmmunitionSetupView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/tank_setup/ammunition_setup/base_hangar.py", 
    "first_line": 159, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.ammunition_setup.hangar.BaseHangarAmmunitionSetupView._removeListeners

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_setup.hangar.BaseHangarAmmunitionSetupView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/tank_setup/ammunition_setup/base_hangar.py", 
    "first_line": 235, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.ammunition_setup.hangar.BaseHangarAmmunitionSetupView._updateAmmunitionPanel

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_setup.hangar.BaseHangarAmmunitionSetupView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "sectionName"
    ], 
    "code_flags": 67, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/impl/lobby/tank_setup/ammunition_setup/base_hangar.py", 
    "first_line": 263, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.ammunition_setup.hangar.BaseHangarAmmunitionSetupView.createToolTipContent

- Kind: method
- Signature: (self, event, contentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_setup.hangar.BaseHangarAmmunitionSetupView", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "event", 
      "contentID"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/tank_setup/ammunition_setup/base_hangar.py", 
    "first_line": 86, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.ammunition_setup.hangar.BaseHangarAmmunitionSetupView.getSelectedSetup

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_setup.hangar.BaseHangarAmmunitionSetupView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/tank_setup/ammunition_setup/base_hangar.py", 
    "first_line": 128, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.ammunition_setup.hangar.BaseHangarAmmunitionSetupView.getVehicleItem

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_setup.hangar.BaseHangarAmmunitionSetupView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/tank_setup/ammunition_setup/base_hangar.py", 
    "first_line": 123, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.ammunition_setup.hangar.BaseHangarAmmunitionSetupView.prbDispatcher

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_setup.hangar.BaseHangarAmmunitionSetupView"
}

### gui.impl.lobby.tank_setup.ammunition_setup.hangar.BaseHangarAmmunitionSetupView.sendSlotAction

- Kind: method
- Signature: (self, args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_setup.hangar.BaseHangarAmmunitionSetupView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "args"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/tank_setup/ammunition_setup/base_hangar.py", 
    "first_line": 113, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.ammunition_setup.hangar.BaseHangarAmmunitionSetupView.setLastSlotAction

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_setup.hangar.BaseHangarAmmunitionSetupView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 79, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/tank_setup/ammunition_setup/base_hangar.py", 
    "first_line": 119, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.impl.lobby.tank_setup.ammunition_setup.hangar.HangarAmmunitionPanel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "_HangarAmmunitionPanel__markHintUsed", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_createAmmunitionGroupsController", 
    "_settingsCore", 
    "onChangeSetupLayoutIndex"
  ], 
  "bases": [
    "gui.impl.common.ammunition_panel.base.BaseAmmunitionPanel"
  ]
}

### gui.impl.lobby.tank_setup.ammunition_setup.hangar.HangarAmmunitionPanel._HangarAmmunitionPanel__markHintUsed

- Kind: method
- Signature: (self, groupId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_setup.hangar.HangarAmmunitionPanel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "groupId"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/tank_setup/ammunition_panel/hangar.py", 
    "first_line": 36, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.ammunition_setup.hangar.HangarAmmunitionPanel._createAmmunitionGroupsController

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_setup.hangar.HangarAmmunitionPanel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicle"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/tank_setup/ammunition_panel/hangar.py", 
    "first_line": 33, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.ammunition_setup.hangar.HangarAmmunitionPanel.onChangeSetupLayoutIndex

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_setup.hangar.HangarAmmunitionPanel", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/client_common/adisp.py", 
    "first_line": 173, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.impl.lobby.tank_setup.ammunition_setup.hangar.HangarAmmunitionSetupView

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "_HangarAmmunitionSetupView__getTankSetupBuilder", 
    "_HangarAmmunitionSetupView__onWotPlusDataChanged", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_createAmmunitionPanel", 
    "_createMainTankSetup", 
    "_createOptionalDevicesAssistantPanel", 
    "_finalize", 
    "_initialize", 
    "_wotPlusController"
  ], 
  "bases": [
    "gui.impl.lobby.tank_setup.ammunition_setup.base_hangar.BaseHangarAmmunitionSetupView", 
    "gui.prb_control.entities.listener.IGlobalListener"
  ]
}

### gui.impl.lobby.tank_setup.ammunition_setup.hangar.HangarAmmunitionSetupView._HangarAmmunitionSetupView__getTankSetupBuilder

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_setup.hangar.HangarAmmunitionSetupView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/tank_setup/ammunition_setup/hangar.py", 
    "first_line": 54, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.ammunition_setup.hangar.HangarAmmunitionSetupView._HangarAmmunitionSetupView__onWotPlusDataChanged

- Kind: method
- Signature: (self, isEnabledVal)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_setup.hangar.HangarAmmunitionSetupView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "isEnabledVal"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/tank_setup/ammunition_setup/hangar.py", 
    "first_line": 57, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.ammunition_setup.hangar.HangarAmmunitionSetupView._createAmmunitionPanel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_setup.hangar.HangarAmmunitionSetupView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/tank_setup/ammunition_setup/hangar.py", 
    "first_line": 50, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.ammunition_setup.hangar.HangarAmmunitionSetupView._createMainTankSetup

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_setup.hangar.HangarAmmunitionSetupView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/tank_setup/ammunition_setup/hangar.py", 
    "first_line": 47, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.ammunition_setup.hangar.HangarAmmunitionSetupView._createOptionalDevicesAssistantPanel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_setup.hangar.HangarAmmunitionSetupView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/tank_setup/ammunition_setup/hangar.py", 
    "first_line": 30, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.ammunition_setup.hangar.HangarAmmunitionSetupView._finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_setup.hangar.HangarAmmunitionSetupView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/tank_setup/ammunition_setup/hangar.py", 
    "first_line": 26, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.ammunition_setup.hangar.HangarAmmunitionSetupView._initialize

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_setup.hangar.HangarAmmunitionSetupView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 79, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/tank_setup/ammunition_setup/hangar.py", 
    "first_line": 22, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.impl.lobby.tank_setup.ammunition_setup.hangar.HangarMainTankSetupView

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_doSwitch", 
    "currentInteractor"
  ], 
  "bases": [
    "gui.impl.lobby.tank_setup.main_tank_setup.base.MainTankSetupView"
  ]
}

### gui.impl.lobby.tank_setup.ammunition_setup.hangar.HangarMainTankSetupView._doSwitch

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_setup.hangar.HangarMainTankSetupView", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 24607, 
    "defaults": [], 
    "filename": "scripts/common/wg_async.py", 
    "first_line": 69, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.impl.lobby.tank_setup.ammunition_setup.hangar.HangarMainTankSetupView.currentInteractor

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_setup.hangar.HangarMainTankSetupView"
}

### gui.impl.lobby.tank_setup.ammunition_setup.hangar.HangarTankSetupBuilder

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "configureComponents"
  ], 
  "bases": [
    "gui.impl.lobby.tank_setup.tank_setup_builder.TankSetupBuilder"
  ]
}

### gui.impl.lobby.tank_setup.ammunition_setup.hangar.HangarTankSetupBuilder.configureComponents

- Kind: method
- Signature: (self, viewModel)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_setup.hangar.HangarTankSetupBuilder", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "viewModel"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/tank_setup/tank_setup_builder.py", 
    "first_line": 63, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.ammunition_setup.hangar.IGlobalListener

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "onPrbEntitySwitched", 
    "onPrbEntitySwitching", 
    "startGlobalListening", 
    "stopGlobalListening"
  ], 
  "bases": [
    "gui.prb_control.entities.base.legacy.listener.ILegacyListener", 
    "gui.prb_control.entities.base.unit.listener.IUnitListener", 
    "gui.prb_control.entities.base.pre_queue.listener.IPreQueueListener", 
    "gui.prb_control.entities.base.unit.listener.IStrongholdListener", 
    "gui.prb_control.entities.base.listener.IPrbListener"
  ]
}

### gui.impl.lobby.tank_setup.ammunition_setup.hangar.IGlobalListener.onPrbEntitySwitched

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_setup.hangar.IGlobalListener", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/listener.py", 
    "first_line": 12, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.ammunition_setup.hangar.IGlobalListener.onPrbEntitySwitching

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_setup.hangar.IGlobalListener", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/listener.py", 
    "first_line": 9, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.ammunition_setup.hangar.IGlobalListener.startGlobalListening

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_setup.hangar.IGlobalListener", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/listener.py", 
    "first_line": 15, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.ammunition_setup.hangar.IGlobalListener.stopGlobalListening

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_setup.hangar.IGlobalListener", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/listener.py", 
    "first_line": 19, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.ammunition_setup.hangar.IWotPlusController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 45, 
  "attribute_names": [
    "activateProBoostOnVehicle", 
    "activateWotPlusDev", 
    "canBeProBoosted", 
    "getActiveSubscriptionPlatform", 
    "getBillingPeriod", 
    "getCrewAssistOrderSets", 
    "getExclusiveVehicles", 
    "getExpiryTime", 
    "getFormattedDailyAttendanceBonuses", 
    "getGoldReserve", 
    "getMostPopularOptDevicesLoadout", 
    "getNextBillingTime", 
    "getOptDeviceAssistPresets", 
    "getProBoostActivationTime", 
    "getProBoostedVehicleInvID", 
    "getSRCAssetManager", 
    "getServiceRecordBackgroundID", 
    "getServiceRecordRibbonID", 
    "getSettingsStorage", 
    "getStartTime", 
    "getState", 
    "getTier", 
    "getVehicleIDWithIdleXP", 
    "hasCrewAssistOrderSets", 
    "hasOptDeviceAssistLoadout", 
    "hasSteamSubscription", 
    "hasSubscription", 
    "hasVehicleCrewIdleXP", 
    "isCrewAssistEnabled", 
    "isDailyAttendanceQuest", 
    "isFreeToDemount", 
    "isSubscriptionBoughtViaPlatform", 
    "isWotPlusVisible", 
    "onAttendanceUpdated", 
    "onDailyAttendanceUpdate", 
    "onDataChanged", 
    "onEnabledStatusChanged", 
    "onPendingRentChanged", 
    "onProBoostCooldownIsFinished", 
    "processSwitchNotifications", 
    "selectIdleCrewXPVehicle", 
    "simulateNewGameDay", 
    "simulateWGMoneyBalanceUpdate", 
    "toggleWotPlusDev", 
    "validateCrewAssistOrderSets"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

### gui.impl.lobby.tank_setup.ammunition_setup.hangar.IWotPlusController.activateProBoostOnVehicle

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_setup.hangar.IWotPlusController", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "vehicleInvID", 
      "successCallback", 
      "errorCallback"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3148, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.ammunition_setup.hangar.IWotPlusController.activateWotPlusDev

- Kind: method
- Signature: (self, expirySecondsInFuture)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_setup.hangar.IWotPlusController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "expirySecondsInFuture"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3238, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.ammunition_setup.hangar.IWotPlusController.canBeProBoosted

- Kind: method
- Signature: (self, vehicleCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_setup.hangar.IWotPlusController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicleCD"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3336, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.ammunition_setup.hangar.IWotPlusController.getActiveSubscriptionPlatform

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_setup.hangar.IWotPlusController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3192, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.ammunition_setup.hangar.IWotPlusController.getBillingPeriod

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_setup.hangar.IWotPlusController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3163, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.ammunition_setup.hangar.IWotPlusController.getCrewAssistOrderSets

- Kind: method
- Signature: (self, vehIntCD, tankmanRole)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_setup.hangar.IWotPlusController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "vehIntCD", 
      "tankmanRole"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3316, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.ammunition_setup.hangar.IWotPlusController.getExclusiveVehicles

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_setup.hangar.IWotPlusController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3225, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.ammunition_setup.hangar.IWotPlusController.getExpiryTime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_setup.hangar.IWotPlusController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3200, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.ammunition_setup.hangar.IWotPlusController.getFormattedDailyAttendanceBonuses

- Kind: method
- Signature: (self, bonuses)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_setup.hangar.IWotPlusController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "bonuses"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3280, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.ammunition_setup.hangar.IWotPlusController.getGoldReserve

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_setup.hangar.IWotPlusController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3210, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.ammunition_setup.hangar.IWotPlusController.getMostPopularOptDevicesLoadout

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_setup.hangar.IWotPlusController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicle"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3304, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.ammunition_setup.hangar.IWotPlusController.getNextBillingTime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_setup.hangar.IWotPlusController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3287, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.ammunition_setup.hangar.IWotPlusController.getOptDeviceAssistPresets

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_setup.hangar.IWotPlusController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicle"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3300, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.ammunition_setup.hangar.IWotPlusController.getProBoostActivationTime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_setup.hangar.IWotPlusController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3173, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.ammunition_setup.hangar.IWotPlusController.getProBoostedVehicleInvID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_setup.hangar.IWotPlusController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3168, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.ammunition_setup.hangar.IWotPlusController.getSRCAssetManager

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_setup.hangar.IWotPlusController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3340, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.ammunition_setup.hangar.IWotPlusController.getServiceRecordBackgroundID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_setup.hangar.IWotPlusController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3328, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.ammunition_setup.hangar.IWotPlusController.getServiceRecordRibbonID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_setup.hangar.IWotPlusController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3332, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.ammunition_setup.hangar.IWotPlusController.getSettingsStorage

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_setup.hangar.IWotPlusController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3324, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.ammunition_setup.hangar.IWotPlusController.getStartTime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_setup.hangar.IWotPlusController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3205, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.ammunition_setup.hangar.IWotPlusController.getState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_setup.hangar.IWotPlusController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3183, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.ammunition_setup.hangar.IWotPlusController.getTier

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_setup.hangar.IWotPlusController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3158, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.ammunition_setup.hangar.IWotPlusController.getVehicleIDWithIdleXP

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_setup.hangar.IWotPlusController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3220, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.ammunition_setup.hangar.IWotPlusController.hasCrewAssistOrderSets

- Kind: method
- Signature: (self, vehIntCD, tankmanRole)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_setup.hangar.IWotPlusController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "vehIntCD", 
      "tankmanRole"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3312, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.ammunition_setup.hangar.IWotPlusController.hasOptDeviceAssistLoadout

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_setup.hangar.IWotPlusController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicle"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3295, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.ammunition_setup.hangar.IWotPlusController.hasSteamSubscription

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_setup.hangar.IWotPlusController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3187, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.ammunition_setup.hangar.IWotPlusController.hasSubscription

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_setup.hangar.IWotPlusController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3153, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.ammunition_setup.hangar.IWotPlusController.hasVehicleCrewIdleXP

- Kind: method
- Signature: (self, vehicleInvID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_setup.hangar.IWotPlusController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicleInvID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3215, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.ammunition_setup.hangar.IWotPlusController.isCrewAssistEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_setup.hangar.IWotPlusController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3308, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.ammunition_setup.hangar.IWotPlusController.isDailyAttendanceQuest

- Kind: method
- Signature: (self, questID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_setup.hangar.IWotPlusController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "questID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3273, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.ammunition_setup.hangar.IWotPlusController.isFreeToDemount

- Kind: method
- Signature: (self, device)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_setup.hangar.IWotPlusController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "device"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3178, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.ammunition_setup.hangar.IWotPlusController.isSubscriptionBoughtViaPlatform

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_setup.hangar.IWotPlusController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3196, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.ammunition_setup.hangar.IWotPlusController.isWotPlusVisible

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_setup.hangar.IWotPlusController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3262, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.ammunition_setup.hangar.IWotPlusController.onDailyAttendanceUpdate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_setup.hangar.IWotPlusController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3266, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.ammunition_setup.hangar.IWotPlusController.processSwitchNotifications

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_setup.hangar.IWotPlusController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3135, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.ammunition_setup.hangar.IWotPlusController.selectIdleCrewXPVehicle

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_setup.hangar.IWotPlusController", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "vehicleInvID", 
      "successCallback", 
      "errorCallback"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3143, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.ammunition_setup.hangar.IWotPlusController.simulateNewGameDay

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_setup.hangar.IWotPlusController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3246, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.ammunition_setup.hangar.IWotPlusController.simulateWGMoneyBalanceUpdate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_setup.hangar.IWotPlusController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3254, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.ammunition_setup.hangar.IWotPlusController.toggleWotPlusDev

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_setup.hangar.IWotPlusController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3230, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.ammunition_setup.hangar.IWotPlusController.validateCrewAssistOrderSets

- Kind: method
- Signature: (self, orderSets)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_setup.hangar.IWotPlusController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "orderSets"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3320, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.ammunition_setup.hangar.OptionalDevicesAssistantView

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 22, 
  "attribute_names": [
    "_OptionalDevicesAssistantView__createPreset", 
    "_OptionalDevicesAssistantView__isSuitableVehicle", 
    "_OptionalDevicesAssistantView__isVehicleDataAvailable", 
    "_OptionalDevicesAssistantView__onDataChanged", 
    "_OptionalDevicesAssistantView__onPresetSelected", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_addListeners", 
    "_comp7onslaughtCtrl", 
    "_fillVehicleLoadoutsData", 
    "_itemsCache", 
    "_queueType", 
    "_removeListeners", 
    "_wotPlusCtrl", 
    "fillModel", 
    "onLoading", 
    "showHiddenState", 
    "showNoDataState", 
    "updateVehicle", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.common.base_sub_model_view.BaseSubModelView"
  ]
}

### gui.impl.lobby.tank_setup.ammunition_setup.hangar.OptionalDevicesAssistantView._OptionalDevicesAssistantView__createPreset

- Kind: method
- Signature: (self, presetType, resultType, resultVehicle, loadouts)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_setup.hangar.OptionalDevicesAssistantView", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "presetType", 
      "resultType", 
      "resultVehicle", 
      "loadouts"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/tank_setup/optional_devices_assistant/hangar.py", 
    "first_line": 192, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.ammunition_setup.hangar.OptionalDevicesAssistantView._OptionalDevicesAssistantView__isSuitableVehicle

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_setup.hangar.OptionalDevicesAssistantView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicle"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/tank_setup/optional_devices_assistant/hangar.py", 
    "first_line": 169, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.ammunition_setup.hangar.OptionalDevicesAssistantView._OptionalDevicesAssistantView__isVehicleDataAvailable

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_setup.hangar.OptionalDevicesAssistantView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicle"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/tank_setup/optional_devices_assistant/hangar.py", 
    "first_line": 179, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.ammunition_setup.hangar.OptionalDevicesAssistantView._OptionalDevicesAssistantView__onDataChanged

- Kind: method
- Signature: (self, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_setup.hangar.OptionalDevicesAssistantView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "_"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/tank_setup/optional_devices_assistant/hangar.py", 
    "first_line": 165, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.ammunition_setup.hangar.OptionalDevicesAssistantView._OptionalDevicesAssistantView__onPresetSelected

- Kind: method
- Signature: (*args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_setup.hangar.OptionalDevicesAssistantView", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16407, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gui_decorators.py", 
    "first_line": 29, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.ammunition_setup.hangar.OptionalDevicesAssistantView._addListeners

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_setup.hangar.OptionalDevicesAssistantView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/tank_setup/optional_devices_assistant/hangar.py", 
    "first_line": 130, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.ammunition_setup.hangar.OptionalDevicesAssistantView._fillVehicleLoadoutsData

- Kind: method
- Signature: (self, loadouts)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_setup.hangar.OptionalDevicesAssistantView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "loadouts"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/tank_setup/optional_devices_assistant/hangar.py", 
    "first_line": 146, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.ammunition_setup.hangar.OptionalDevicesAssistantView._removeListeners

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_setup.hangar.OptionalDevicesAssistantView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/tank_setup/optional_devices_assistant/hangar.py", 
    "first_line": 138, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.ammunition_setup.hangar.OptionalDevicesAssistantView.fillModel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_setup.hangar.OptionalDevicesAssistantView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/tank_setup/optional_devices_assistant/hangar.py", 
    "first_line": 89, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.ammunition_setup.hangar.OptionalDevicesAssistantView.onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_setup.hangar.OptionalDevicesAssistantView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 79, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/tank_setup/optional_devices_assistant/hangar.py", 
    "first_line": 82, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.impl.lobby.tank_setup.ammunition_setup.hangar.OptionalDevicesAssistantView.showHiddenState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_setup.hangar.OptionalDevicesAssistantView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/tank_setup/optional_devices_assistant/hangar.py", 
    "first_line": 127, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.ammunition_setup.hangar.OptionalDevicesAssistantView.showNoDataState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_setup.hangar.OptionalDevicesAssistantView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/tank_setup/optional_devices_assistant/hangar.py", 
    "first_line": 124, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.ammunition_setup.hangar.OptionalDevicesAssistantView.updateVehicle

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_setup.hangar.OptionalDevicesAssistantView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "_"
    ], 
    "code_flags": 67, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/impl/lobby/tank_setup/optional_devices_assistant/hangar.py", 
    "first_line": 86, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.ammunition_setup.hangar.OptionalDevicesAssistantView.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_setup.hangar.OptionalDevicesAssistantView"
}

### gui.impl.lobby.tank_setup.ammunition_setup.hangar.QUEUE_TYPE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 36, 
  "attribute_names": [
    "ALL", 
    "BASE_ON_DEQUEUE", 
    "BATTLE_ROYALE", 
    "BATTLE_ROYALE_TOURNAMENT", 
    "COMP7", 
    "COMP7_LIGHT", 
    "COMPANIES", 
    "EPIC", 
    "EVENT_BATTLES", 
    "FALLOUT", 
    "FALLOUT_CLASSIC", 
    "FALLOUT_MULTITEAM", 
    "FUN_RANDOM", 
    "FUN_RANDOM_RANGE", 
    "GRINCH", 
    "LAST_STAND", 
    "LAST_STAND_HARD", 
    "LAST_STAND_MEDIUM", 
    "MAPBOX", 
    "MAPS_TRAINING", 
    "RANDOMS", 
    "RANDOM_NP2", 
    "RANKED", 
    "REMOVED", 
    "RTS", 
    "RTS_1x1", 
    "RTS_BOOTCAMP", 
    "SPEC_BATTLE", 
    "STORY_MODE", 
    "STRONGHOLD_UNITS", 
    "TOURNAMENT_UNITS", 
    "UNITS", 
    "UNIT_ASSEMBLER", 
    "UNKNOWN", 
    "VOLUNTEERS", 
    "WINBACK"
  ], 
  "bases": []
}

### gui.impl.lobby.tank_setup.ammunition_setup.hangar._logger

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    {
      "name": "disabled", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "manager", 
      "type": "logging.Manager"
    }, 
    {
      "name": "propagate", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "name", 
      "type": "__builtin__.str"
    }, 
    {
      "name": "filters", 
      "type": "__builtin__.list"
    }, 
    {
      "name": "handlers", 
      "type": "__builtin__.list"
    }, 
    {
      "name": "parent", 
      "type": "BWLogging.BWLogger"
    }, 
    {
      "name": "level", 
      "type": "__builtin__.int"
    }
  ], 
  "class": "BWLogging.BWLogger"
}

### gui.impl.lobby.tank_setup.ammunition_setup.hangar.g_currentVehicle

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    {
      "name": "_CachedVehicle__onVehicleChangedCallback", 
      "type": "__builtin__.NoneType"
    }, 
    {
      "name": "onChanged", 
      "type": "Event.Event"
    }, 
    {
      "name": "_CachedVehicle__changeCallbackID", 
      "type": "__builtin__.NoneType"
    }, 
    {
      "name": "_eManager", 
      "type": "Event.EventManager"
    }, 
    {
      "name": "_CurrentVehicle__vehInvID", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "onChangeStarted", 
      "type": "Event.Event"
    }
  ], 
  "class": "CurrentVehicle._CurrentVehicle"
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- gui.impl.lobby.tank_setup.ammunition_setup.hangar.BaseHangarAmmunitionSetupView — DECLARES_METHOD → gui.impl.lobby.tank_setup.ammunition_setup.hangar.BaseHangarAmmunitionSetupView._BaseHangarAmmunitionSetupView__createCopyVehicle (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_setup.hangar.BaseHangarAmmunitionSetupView — DECLARES_METHOD → gui.impl.lobby.tank_setup.ammunition_setup.hangar.BaseHangarAmmunitionSetupView._BaseHangarAmmunitionSetupView__onAnimationEnd (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_setup.hangar.BaseHangarAmmunitionSetupView — DECLARES_METHOD → gui.impl.lobby.tank_setup.ammunition_setup.hangar.BaseHangarAmmunitionSetupView._BaseHangarAmmunitionSetupView__onCloseView (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_setup.hangar.BaseHangarAmmunitionSetupView — DECLARES_METHOD → gui.impl.lobby.tank_setup.ammunition_setup.hangar.BaseHangarAmmunitionSetupView._BaseHangarAmmunitionSetupView__onDragDropSwap (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_setup.hangar.BaseHangarAmmunitionSetupView — DECLARES_METHOD → gui.impl.lobby.tank_setup.ammunition_setup.hangar.BaseHangarAmmunitionSetupView._BaseHangarAmmunitionSetupView__onResized (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_setup.hangar.BaseHangarAmmunitionSetupView — DECLARES_METHOD → gui.impl.lobby.tank_setup.ammunition_setup.hangar.BaseHangarAmmunitionSetupView._BaseHangarAmmunitionSetupView__onSpecializationSelect (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_setup.hangar.BaseHangarAmmunitionSetupView — DECLARES_METHOD → gui.impl.lobby.tank_setup.ammunition_setup.hangar.BaseHangarAmmunitionSetupView._BaseHangarAmmunitionSetupView__onViewRendered (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_setup.hangar.BaseHangarAmmunitionSetupView — DECLARES_METHOD → gui.impl.lobby.tank_setup.ammunition_setup.hangar.BaseHangarAmmunitionSetupView._BaseHangarAmmunitionSetupView__updateTTC (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_setup.hangar.BaseHangarAmmunitionSetupView — DECLARES_METHOD → gui.impl.lobby.tank_setup.ammunition_setup.hangar.BaseHangarAmmunitionSetupView._addListeners (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_setup.hangar.BaseHangarAmmunitionSetupView — DECLARES_METHOD → gui.impl.lobby.tank_setup.ammunition_setup.hangar.BaseHangarAmmunitionSetupView._closeConfirmator (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_setup.hangar.BaseHangarAmmunitionSetupView — DECLARES_METHOD → gui.impl.lobby.tank_setup.ammunition_setup.hangar.BaseHangarAmmunitionSetupView._closeWindow (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_setup.hangar.BaseHangarAmmunitionSetupView — DECLARES_METHOD → gui.impl.lobby.tank_setup.ammunition_setup.hangar.BaseHangarAmmunitionSetupView._createAmmunitionPanel (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_setup.hangar.BaseHangarAmmunitionSetupView — DECLARES_METHOD → gui.impl.lobby.tank_setup.ammunition_setup.hangar.BaseHangarAmmunitionSetupView._createBlur (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_setup.hangar.BaseHangarAmmunitionSetupView — DECLARES_METHOD → gui.impl.lobby.tank_setup.ammunition_setup.hangar.BaseHangarAmmunitionSetupView._createMainTankSetup (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_setup.hangar.BaseHangarAmmunitionSetupView — DECLARES_METHOD → gui.impl.lobby.tank_setup.ammunition_setup.hangar.BaseHangarAmmunitionSetupView._createVehicleItem (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_setup.hangar.BaseHangarAmmunitionSetupView — DECLARES_METHOD → gui.impl.lobby.tank_setup.ammunition_setup.hangar.BaseHangarAmmunitionSetupView._finalize (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_setup.hangar.BaseHangarAmmunitionSetupView — DECLARES_METHOD → gui.impl.lobby.tank_setup.ammunition_setup.hangar.BaseHangarAmmunitionSetupView._getBackportContextMenuData (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_setup.hangar.BaseHangarAmmunitionSetupView — DECLARES_METHOD → gui.impl.lobby.tank_setup.ammunition_setup.hangar.BaseHangarAmmunitionSetupView._getBackportTooltipData (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_setup.hangar.BaseHangarAmmunitionSetupView — DECLARES_METHOD → gui.impl.lobby.tank_setup.ammunition_setup.hangar.BaseHangarAmmunitionSetupView._getEquipmentsPairs (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_setup.hangar.BaseHangarAmmunitionSetupView — DECLARES_METHOD → gui.impl.lobby.tank_setup.ammunition_setup.hangar.BaseHangarAmmunitionSetupView._initialize (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_setup.hangar.BaseHangarAmmunitionSetupView — DECLARES_METHOD → gui.impl.lobby.tank_setup.ammunition_setup.hangar.BaseHangarAmmunitionSetupView._onAcceptComplete (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_setup.hangar.BaseHangarAmmunitionSetupView — DECLARES_METHOD → gui.impl.lobby.tank_setup.ammunition_setup.hangar.BaseHangarAmmunitionSetupView._onClose (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_setup.hangar.BaseHangarAmmunitionSetupView — DECLARES_METHOD → gui.impl.lobby.tank_setup.ammunition_setup.hangar.BaseHangarAmmunitionSetupView._onLoading (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_setup.hangar.BaseHangarAmmunitionSetupView — DECLARES_METHOD → gui.impl.lobby.tank_setup.ammunition_setup.hangar.BaseHangarAmmunitionSetupView._onSyncCompleted (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_setup.hangar.BaseHangarAmmunitionSetupView — DECLARES_METHOD → gui.impl.lobby.tank_setup.ammunition_setup.hangar.BaseHangarAmmunitionSetupView._recreateVehicleItem (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_setup.hangar.BaseHangarAmmunitionSetupView — DECLARES_METHOD → gui.impl.lobby.tank_setup.ammunition_setup.hangar.BaseHangarAmmunitionSetupView._recreateVehicleSetups (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_setup.hangar.BaseHangarAmmunitionSetupView — DECLARES_METHOD → gui.impl.lobby.tank_setup.ammunition_setup.hangar.BaseHangarAmmunitionSetupView._removeListeners (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_setup.hangar.BaseHangarAmmunitionSetupView — DECLARES_METHOD → gui.impl.lobby.tank_setup.ammunition_setup.hangar.BaseHangarAmmunitionSetupView._updateAmmunitionPanel (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_setup.hangar.BaseHangarAmmunitionSetupView — DECLARES_METHOD → gui.impl.lobby.tank_setup.ammunition_setup.hangar.BaseHangarAmmunitionSetupView.createToolTipContent (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_setup.hangar.BaseHangarAmmunitionSetupView — DECLARES_METHOD → gui.impl.lobby.tank_setup.ammunition_setup.hangar.BaseHangarAmmunitionSetupView.getSelectedSetup (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_setup.hangar.BaseHangarAmmunitionSetupView — DECLARES_METHOD → gui.impl.lobby.tank_setup.ammunition_setup.hangar.BaseHangarAmmunitionSetupView.getVehicleItem (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_setup.hangar.BaseHangarAmmunitionSetupView — DECLARES_METHOD → gui.impl.lobby.tank_setup.ammunition_setup.hangar.BaseHangarAmmunitionSetupView.sendSlotAction (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_setup.hangar.BaseHangarAmmunitionSetupView — DECLARES_METHOD → gui.impl.lobby.tank_setup.ammunition_setup.hangar.BaseHangarAmmunitionSetupView.setLastSlotAction (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_setup.hangar.BaseHangarAmmunitionSetupView — DECLARES_PROPERTY → gui.impl.lobby.tank_setup.ammunition_setup.hangar.BaseHangarAmmunitionSetupView.prbDispatcher (Runtime property descriptor)
- gui.impl.lobby.tank_setup.ammunition_setup.hangar.BaseHangarAmmunitionSetupView — INHERITS → gui.impl.lobby.tank_setup.ammunition_setup.base.BaseAmmunitionSetupView (Runtime class __bases__)
- gui.impl.lobby.tank_setup.ammunition_setup.hangar.HangarAmmunitionPanel — DECLARES_METHOD → gui.impl.lobby.tank_setup.ammunition_setup.hangar.HangarAmmunitionPanel._HangarAmmunitionPanel__markHintUsed (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_setup.hangar.HangarAmmunitionPanel — DECLARES_METHOD → gui.impl.lobby.tank_setup.ammunition_setup.hangar.HangarAmmunitionPanel._createAmmunitionGroupsController (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_setup.hangar.HangarAmmunitionPanel — DECLARES_METHOD → gui.impl.lobby.tank_setup.ammunition_setup.hangar.HangarAmmunitionPanel.onChangeSetupLayoutIndex (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_setup.hangar.HangarAmmunitionPanel — INHERITS → gui.impl.common.ammunition_panel.base.BaseAmmunitionPanel (Runtime class __bases__)
- gui.impl.lobby.tank_setup.ammunition_setup.hangar.HangarAmmunitionSetupView — DECLARES_METHOD → gui.impl.lobby.tank_setup.ammunition_setup.hangar.HangarAmmunitionSetupView._HangarAmmunitionSetupView__getTankSetupBuilder (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_setup.hangar.HangarAmmunitionSetupView — DECLARES_METHOD → gui.impl.lobby.tank_setup.ammunition_setup.hangar.HangarAmmunitionSetupView._HangarAmmunitionSetupView__onWotPlusDataChanged (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_setup.hangar.HangarAmmunitionSetupView — DECLARES_METHOD → gui.impl.lobby.tank_setup.ammunition_setup.hangar.HangarAmmunitionSetupView._createAmmunitionPanel (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_setup.hangar.HangarAmmunitionSetupView — DECLARES_METHOD → gui.impl.lobby.tank_setup.ammunition_setup.hangar.HangarAmmunitionSetupView._createMainTankSetup (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_setup.hangar.HangarAmmunitionSetupView — DECLARES_METHOD → gui.impl.lobby.tank_setup.ammunition_setup.hangar.HangarAmmunitionSetupView._createOptionalDevicesAssistantPanel (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_setup.hangar.HangarAmmunitionSetupView — DECLARES_METHOD → gui.impl.lobby.tank_setup.ammunition_setup.hangar.HangarAmmunitionSetupView._finalize (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_setup.hangar.HangarAmmunitionSetupView — DECLARES_METHOD → gui.impl.lobby.tank_setup.ammunition_setup.hangar.HangarAmmunitionSetupView._initialize (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_setup.hangar.HangarAmmunitionSetupView — INHERITS → gui.impl.lobby.tank_setup.ammunition_setup.base_hangar.BaseHangarAmmunitionSetupView (Runtime class __bases__)
- gui.impl.lobby.tank_setup.ammunition_setup.hangar.HangarAmmunitionSetupView — INHERITS → gui.prb_control.entities.listener.IGlobalListener (Runtime class __bases__)
- gui.impl.lobby.tank_setup.ammunition_setup.hangar.HangarMainTankSetupView — DECLARES_METHOD → gui.impl.lobby.tank_setup.ammunition_setup.hangar.HangarMainTankSetupView._doSwitch (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_setup.hangar.HangarMainTankSetupView — DECLARES_PROPERTY → gui.impl.lobby.tank_setup.ammunition_setup.hangar.HangarMainTankSetupView.currentInteractor (Runtime property descriptor)
- gui.impl.lobby.tank_setup.ammunition_setup.hangar.HangarMainTankSetupView — INHERITS → gui.impl.lobby.tank_setup.main_tank_setup.base.MainTankSetupView (Runtime class __bases__)
- gui.impl.lobby.tank_setup.ammunition_setup.hangar.HangarTankSetupBuilder — DECLARES_METHOD → gui.impl.lobby.tank_setup.ammunition_setup.hangar.HangarTankSetupBuilder.configureComponents (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_setup.hangar.HangarTankSetupBuilder — INHERITS → gui.impl.lobby.tank_setup.tank_setup_builder.TankSetupBuilder (Runtime class __bases__)
- gui.impl.lobby.tank_setup.ammunition_setup.hangar.IGlobalListener — DECLARES_METHOD → gui.impl.lobby.tank_setup.ammunition_setup.hangar.IGlobalListener.onPrbEntitySwitched (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_setup.hangar.IGlobalListener — DECLARES_METHOD → gui.impl.lobby.tank_setup.ammunition_setup.hangar.IGlobalListener.onPrbEntitySwitching (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_setup.hangar.IGlobalListener — DECLARES_METHOD → gui.impl.lobby.tank_setup.ammunition_setup.hangar.IGlobalListener.startGlobalListening (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_setup.hangar.IGlobalListener — DECLARES_METHOD → gui.impl.lobby.tank_setup.ammunition_setup.hangar.IGlobalListener.stopGlobalListening (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_setup.hangar.IGlobalListener — INHERITS → gui.prb_control.entities.base.legacy.listener.ILegacyListener (Runtime class __bases__)
- gui.impl.lobby.tank_setup.ammunition_setup.hangar.IGlobalListener — INHERITS → gui.prb_control.entities.base.listener.IPrbListener (Runtime class __bases__)
- gui.impl.lobby.tank_setup.ammunition_setup.hangar.IGlobalListener — INHERITS → gui.prb_control.entities.base.pre_queue.listener.IPreQueueListener (Runtime class __bases__)
- gui.impl.lobby.tank_setup.ammunition_setup.hangar.IGlobalListener — INHERITS → gui.prb_control.entities.base.unit.listener.IStrongholdListener (Runtime class __bases__)
- gui.impl.lobby.tank_setup.ammunition_setup.hangar.IGlobalListener — INHERITS → gui.prb_control.entities.base.unit.listener.IUnitListener (Runtime class __bases__)
- gui.impl.lobby.tank_setup.ammunition_setup.hangar.IWotPlusController — DECLARES_METHOD → gui.impl.lobby.tank_setup.ammunition_setup.hangar.IWotPlusController.activateProBoostOnVehicle (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_setup.hangar.IWotPlusController — DECLARES_METHOD → gui.impl.lobby.tank_setup.ammunition_setup.hangar.IWotPlusController.activateWotPlusDev (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_setup.hangar.IWotPlusController — DECLARES_METHOD → gui.impl.lobby.tank_setup.ammunition_setup.hangar.IWotPlusController.canBeProBoosted (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_setup.hangar.IWotPlusController — DECLARES_METHOD → gui.impl.lobby.tank_setup.ammunition_setup.hangar.IWotPlusController.getActiveSubscriptionPlatform (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_setup.hangar.IWotPlusController — DECLARES_METHOD → gui.impl.lobby.tank_setup.ammunition_setup.hangar.IWotPlusController.getBillingPeriod (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_setup.hangar.IWotPlusController — DECLARES_METHOD → gui.impl.lobby.tank_setup.ammunition_setup.hangar.IWotPlusController.getCrewAssistOrderSets (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_setup.hangar.IWotPlusController — DECLARES_METHOD → gui.impl.lobby.tank_setup.ammunition_setup.hangar.IWotPlusController.getExclusiveVehicles (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_setup.hangar.IWotPlusController — DECLARES_METHOD → gui.impl.lobby.tank_setup.ammunition_setup.hangar.IWotPlusController.getExpiryTime (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_setup.hangar.IWotPlusController — DECLARES_METHOD → gui.impl.lobby.tank_setup.ammunition_setup.hangar.IWotPlusController.getFormattedDailyAttendanceBonuses (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_setup.hangar.IWotPlusController — DECLARES_METHOD → gui.impl.lobby.tank_setup.ammunition_setup.hangar.IWotPlusController.getGoldReserve (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_setup.hangar.IWotPlusController — DECLARES_METHOD → gui.impl.lobby.tank_setup.ammunition_setup.hangar.IWotPlusController.getMostPopularOptDevicesLoadout (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_setup.hangar.IWotPlusController — DECLARES_METHOD → gui.impl.lobby.tank_setup.ammunition_setup.hangar.IWotPlusController.getNextBillingTime (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_setup.hangar.IWotPlusController — DECLARES_METHOD → gui.impl.lobby.tank_setup.ammunition_setup.hangar.IWotPlusController.getOptDeviceAssistPresets (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_setup.hangar.IWotPlusController — DECLARES_METHOD → gui.impl.lobby.tank_setup.ammunition_setup.hangar.IWotPlusController.getProBoostActivationTime (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_setup.hangar.IWotPlusController — DECLARES_METHOD → gui.impl.lobby.tank_setup.ammunition_setup.hangar.IWotPlusController.getProBoostedVehicleInvID (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_setup.hangar.IWotPlusController — DECLARES_METHOD → gui.impl.lobby.tank_setup.ammunition_setup.hangar.IWotPlusController.getSRCAssetManager (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_setup.hangar.IWotPlusController — DECLARES_METHOD → gui.impl.lobby.tank_setup.ammunition_setup.hangar.IWotPlusController.getServiceRecordBackgroundID (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_setup.hangar.IWotPlusController — DECLARES_METHOD → gui.impl.lobby.tank_setup.ammunition_setup.hangar.IWotPlusController.getServiceRecordRibbonID (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_setup.hangar.IWotPlusController — DECLARES_METHOD → gui.impl.lobby.tank_setup.ammunition_setup.hangar.IWotPlusController.getSettingsStorage (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_setup.hangar.IWotPlusController — DECLARES_METHOD → gui.impl.lobby.tank_setup.ammunition_setup.hangar.IWotPlusController.getStartTime (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_setup.hangar.IWotPlusController — DECLARES_METHOD → gui.impl.lobby.tank_setup.ammunition_setup.hangar.IWotPlusController.getState (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_setup.hangar.IWotPlusController — DECLARES_METHOD → gui.impl.lobby.tank_setup.ammunition_setup.hangar.IWotPlusController.getTier (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_setup.hangar.IWotPlusController — DECLARES_METHOD → gui.impl.lobby.tank_setup.ammunition_setup.hangar.IWotPlusController.getVehicleIDWithIdleXP (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_setup.hangar.IWotPlusController — DECLARES_METHOD → gui.impl.lobby.tank_setup.ammunition_setup.hangar.IWotPlusController.hasCrewAssistOrderSets (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_setup.hangar.IWotPlusController — DECLARES_METHOD → gui.impl.lobby.tank_setup.ammunition_setup.hangar.IWotPlusController.hasOptDeviceAssistLoadout (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_setup.hangar.IWotPlusController — DECLARES_METHOD → gui.impl.lobby.tank_setup.ammunition_setup.hangar.IWotPlusController.hasSteamSubscription (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_setup.hangar.IWotPlusController — DECLARES_METHOD → gui.impl.lobby.tank_setup.ammunition_setup.hangar.IWotPlusController.hasSubscription (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_setup.hangar.IWotPlusController — DECLARES_METHOD → gui.impl.lobby.tank_setup.ammunition_setup.hangar.IWotPlusController.hasVehicleCrewIdleXP (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_setup.hangar.IWotPlusController — DECLARES_METHOD → gui.impl.lobby.tank_setup.ammunition_setup.hangar.IWotPlusController.isCrewAssistEnabled (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_setup.hangar.IWotPlusController — DECLARES_METHOD → gui.impl.lobby.tank_setup.ammunition_setup.hangar.IWotPlusController.isDailyAttendanceQuest (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_setup.hangar.IWotPlusController — DECLARES_METHOD → gui.impl.lobby.tank_setup.ammunition_setup.hangar.IWotPlusController.isFreeToDemount (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_setup.hangar.IWotPlusController — DECLARES_METHOD → gui.impl.lobby.tank_setup.ammunition_setup.hangar.IWotPlusController.isSubscriptionBoughtViaPlatform (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_setup.hangar.IWotPlusController — DECLARES_METHOD → gui.impl.lobby.tank_setup.ammunition_setup.hangar.IWotPlusController.isWotPlusVisible (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_setup.hangar.IWotPlusController — DECLARES_METHOD → gui.impl.lobby.tank_setup.ammunition_setup.hangar.IWotPlusController.onDailyAttendanceUpdate (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_setup.hangar.IWotPlusController — DECLARES_METHOD → gui.impl.lobby.tank_setup.ammunition_setup.hangar.IWotPlusController.processSwitchNotifications (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_setup.hangar.IWotPlusController — DECLARES_METHOD → gui.impl.lobby.tank_setup.ammunition_setup.hangar.IWotPlusController.selectIdleCrewXPVehicle (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_setup.hangar.IWotPlusController — DECLARES_METHOD → gui.impl.lobby.tank_setup.ammunition_setup.hangar.IWotPlusController.simulateNewGameDay (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_setup.hangar.IWotPlusController — DECLARES_METHOD → gui.impl.lobby.tank_setup.ammunition_setup.hangar.IWotPlusController.simulateWGMoneyBalanceUpdate (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_setup.hangar.IWotPlusController — DECLARES_METHOD → gui.impl.lobby.tank_setup.ammunition_setup.hangar.IWotPlusController.toggleWotPlusDev (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_setup.hangar.IWotPlusController — DECLARES_METHOD → gui.impl.lobby.tank_setup.ammunition_setup.hangar.IWotPlusController.validateCrewAssistOrderSets (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_setup.hangar.IWotPlusController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.impl.lobby.tank_setup.ammunition_setup.hangar.OptionalDevicesAssistantView — DECLARES_METHOD → gui.impl.lobby.tank_setup.ammunition_setup.hangar.OptionalDevicesAssistantView._OptionalDevicesAssistantView__createPreset (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_setup.hangar.OptionalDevicesAssistantView — DECLARES_METHOD → gui.impl.lobby.tank_setup.ammunition_setup.hangar.OptionalDevicesAssistantView._OptionalDevicesAssistantView__isSuitableVehicle (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_setup.hangar.OptionalDevicesAssistantView — DECLARES_METHOD → gui.impl.lobby.tank_setup.ammunition_setup.hangar.OptionalDevicesAssistantView._OptionalDevicesAssistantView__isVehicleDataAvailable (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_setup.hangar.OptionalDevicesAssistantView — DECLARES_METHOD → gui.impl.lobby.tank_setup.ammunition_setup.hangar.OptionalDevicesAssistantView._OptionalDevicesAssistantView__onDataChanged (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_setup.hangar.OptionalDevicesAssistantView — DECLARES_METHOD → gui.impl.lobby.tank_setup.ammunition_setup.hangar.OptionalDevicesAssistantView._OptionalDevicesAssistantView__onPresetSelected (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_setup.hangar.OptionalDevicesAssistantView — DECLARES_METHOD → gui.impl.lobby.tank_setup.ammunition_setup.hangar.OptionalDevicesAssistantView._addListeners (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_setup.hangar.OptionalDevicesAssistantView — DECLARES_METHOD → gui.impl.lobby.tank_setup.ammunition_setup.hangar.OptionalDevicesAssistantView._fillVehicleLoadoutsData (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_setup.hangar.OptionalDevicesAssistantView — DECLARES_METHOD → gui.impl.lobby.tank_setup.ammunition_setup.hangar.OptionalDevicesAssistantView._removeListeners (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_setup.hangar.OptionalDevicesAssistantView — DECLARES_METHOD → gui.impl.lobby.tank_setup.ammunition_setup.hangar.OptionalDevicesAssistantView.fillModel (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_setup.hangar.OptionalDevicesAssistantView — DECLARES_METHOD → gui.impl.lobby.tank_setup.ammunition_setup.hangar.OptionalDevicesAssistantView.onLoading (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_setup.hangar.OptionalDevicesAssistantView — DECLARES_METHOD → gui.impl.lobby.tank_setup.ammunition_setup.hangar.OptionalDevicesAssistantView.showHiddenState (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_setup.hangar.OptionalDevicesAssistantView — DECLARES_METHOD → gui.impl.lobby.tank_setup.ammunition_setup.hangar.OptionalDevicesAssistantView.showNoDataState (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_setup.hangar.OptionalDevicesAssistantView — DECLARES_METHOD → gui.impl.lobby.tank_setup.ammunition_setup.hangar.OptionalDevicesAssistantView.updateVehicle (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_setup.hangar.OptionalDevicesAssistantView — DECLARES_PROPERTY → gui.impl.lobby.tank_setup.ammunition_setup.hangar.OptionalDevicesAssistantView.viewModel (Runtime property descriptor)
- gui.impl.lobby.tank_setup.ammunition_setup.hangar.OptionalDevicesAssistantView — INHERITS → gui.impl.common.base_sub_model_view.BaseSubModelView (Runtime class __bases__)
- gui.impl.lobby.tank_setup.ammunition_setup.hangar — EXPOSES_RUNTIME_INSTANCE → BWLogging.BWLogger (Instance found in module global namespace)
- gui.impl.lobby.tank_setup.ammunition_setup.hangar — EXPOSES_RUNTIME_INSTANCE → CurrentVehicle._CurrentVehicle (Instance found in module global namespace)
- gui.impl.lobby.tank_setup.ammunition_setup.hangar — IMPORTS → helpers.dependency (Runtime module namespace reference)
- gui.impl.lobby.tank_setup.ammunition_setup.hangar — IMPORTS → logging (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:23:26Z | runtime_introspection | Read-only REPL inventory: 117 symbols and 122 relationships.
