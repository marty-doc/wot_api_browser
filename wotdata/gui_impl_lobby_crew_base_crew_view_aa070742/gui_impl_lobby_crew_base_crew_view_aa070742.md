# gui.impl.lobby.crew.base_crew_view runtime API

- Module: gui.impl.lobby.crew.base_crew_view
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:19:33Z
- Symbols: 81
- Resources: 0

## Runtime symbols

### gui.impl.lobby.crew.base_crew_view

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 24, 
  "attribute_names": [
    "BaseCrewSoundView", 
    "BaseCrewSubView", 
    "BaseCrewView", 
    "BaseCrewViewModel", 
    "BaseCrewWidgetView", 
    "CREW_SOUND_OVERLAY_SPACE", 
    "CREW_SOUND_SPACE", 
    "IGlobalListener", 
    "IS_FROM_ESCAPE_PARAM", 
    "LOCK_REASON", 
    "NO_SLOT", 
    "NO_TANKMAN", 
    "NO_VEHICLE_ID", 
    "Optional", 
    "R", 
    "TYPE_CHECKING", 
    "ViewImpl", 
    "WindowLayer", 
    "event_dispatcher", 
    "g_playerEvents", 
    "getLobbyStateMachine", 
    "isHangarState", 
    "showChangeCrewMember", 
    "showPersonalCase"
  ]
}

### gui.impl.lobby.crew.base_crew_view.BaseCrewSoundView

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_COMMON_SOUND_SPACE", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry"
  ], 
  "bases": [
    "gui.impl.pub.view_impl.ViewImpl"
  ]
}

### gui.impl.lobby.crew.base_crew_view.BaseCrewSubView

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_COMMON_SOUND_SPACE", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry"
  ], 
  "bases": [
    "gui.impl.lobby.crew.base_crew_view.BaseCrewSoundView"
  ]
}

### gui.impl.lobby.crew.base_crew_view.BaseCrewView

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_fillViewModel", 
    "_onLoading", 
    "_setBackButtonLabel", 
    "_updateViewModel"
  ], 
  "bases": [
    "gui.impl.lobby.crew.base_crew_view.BaseCrewWidgetView"
  ]
}

### gui.impl.lobby.crew.base_crew_view.BaseCrewView._fillViewModel

- Kind: method
- Signature: (self, vm)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.base_crew_view.BaseCrewView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vm"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/base_crew_view.py", 
    "first_line": 249, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.base_crew_view.BaseCrewView._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.base_crew_view.BaseCrewView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 79, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/base_crew_view.py", 
    "first_line": 241, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.impl.lobby.crew.base_crew_view.BaseCrewView._setBackButtonLabel

- Kind: method
- Signature: (self, vm)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.base_crew_view.BaseCrewView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vm"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/base_crew_view.py", 
    "first_line": 254, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.base_crew_view.BaseCrewView._updateViewModel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.base_crew_view.BaseCrewView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/base_crew_view.py", 
    "first_line": 245, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.base_crew_view.BaseCrewViewModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "_initialize", 
    "getBackButtonLabel", 
    "getIsButtonBarVisible", 
    "onAbout", 
    "onBack", 
    "onClose", 
    "onHangar", 
    "setBackButtonLabel", 
    "setIsButtonBarVisible"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

### gui.impl.lobby.crew.base_crew_view.BaseCrewViewModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.base_crew_view.BaseCrewViewModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/crew/common/base_crew_view_model.py", 
    "first_line": 48, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.base_crew_view.BaseCrewViewModel.getBackButtonLabel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.base_crew_view.BaseCrewViewModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/crew/common/base_crew_view_model.py", 
    "first_line": 26, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.base_crew_view.BaseCrewViewModel.getIsButtonBarVisible

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.base_crew_view.BaseCrewViewModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/crew/common/base_crew_view_model.py", 
    "first_line": 40, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.base_crew_view.BaseCrewViewModel.setBackButtonLabel

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.base_crew_view.BaseCrewViewModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/crew/common/base_crew_view_model.py", 
    "first_line": 33, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.base_crew_view.BaseCrewViewModel.setIsButtonBarVisible

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.base_crew_view.BaseCrewViewModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/crew/common/base_crew_view_model.py", 
    "first_line": 44, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.base_crew_view.BaseCrewWidgetView

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 36, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_currentSlotAndTankman", 
    "_destroySubViews", 
    "_finalize", 
    "_findWidgetSlotNextIdx", 
    "_getAutoSelectWidget", 
    "_getCrewBySlotIDX", 
    "_getCrewTankmanIndex", 
    "_getCrewWidgetBaseData", 
    "_getEvents", 
    "_isCrewWidgetButtonBarVisible", 
    "_onAbout", 
    "_onBack", 
    "_onClose", 
    "_onEmptySlotAutoSelect", 
    "_onEmptySlotClick", 
    "_onHangar", 
    "_onLoading", 
    "_onTankmanSlotAutoSelect", 
    "_onTankmanSlotClick", 
    "_onVehicleLockChanged", 
    "_onWidgetChangeCrewClick", 
    "_onWidgetSlotClick", 
    "_setCrewWidget", 
    "_setWidgets", 
    "_subscribe", 
    "_unsubscribe", 
    "bringToFront", 
    "crewWidget", 
    "onBringToFront", 
    "onPrbEntitySwitched", 
    "viewModel", 
    "widgetAutoSelectSlot"
  ], 
  "bases": [
    "gui.impl.lobby.crew.base_crew_view.BaseCrewSoundView", 
    "gui.prb_control.entities.listener.IGlobalListener"
  ]
}

### gui.impl.lobby.crew.base_crew_view.BaseCrewWidgetView._currentSlotAndTankman

- Kind: method
- Signature: (self, tankmanID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.base_crew_view.BaseCrewWidgetView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "tankmanID"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/base_crew_view.py", 
    "first_line": 87, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.base_crew_view.BaseCrewWidgetView._destroySubViews

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.base_crew_view.BaseCrewWidgetView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/base_crew_view.py", 
    "first_line": 189, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.base_crew_view.BaseCrewWidgetView._finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.base_crew_view.BaseCrewWidgetView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/base_crew_view.py", 
    "first_line": 102, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.base_crew_view.BaseCrewWidgetView._findWidgetSlotNextIdx

- Kind: method
- Signature: (self, tankmanID, slotIDX)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.base_crew_view.BaseCrewWidgetView", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "tankmanID", 
      "slotIDX"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/base_crew_view.py", 
    "first_line": 82, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.base_crew_view.BaseCrewWidgetView._getAutoSelectWidget

- Kind: method
- Signature: (self, tankmanID, slotIDX)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.base_crew_view.BaseCrewWidgetView", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "tankmanID", 
      "slotIDX"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/base_crew_view.py", 
    "first_line": 171, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.base_crew_view.BaseCrewWidgetView._getCrewBySlotIDX

- Kind: method
- Signature: (self, slotIDX)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.base_crew_view.BaseCrewWidgetView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "slotIDX"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/base_crew_view.py", 
    "first_line": 160, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.base_crew_view.BaseCrewWidgetView._getCrewTankmanIndex

- Kind: method
- Signature: (self, slotIDX, crew)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.base_crew_view.BaseCrewWidgetView", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "slotIDX", 
      "crew"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/base_crew_view.py", 
    "first_line": 154, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.base_crew_view.BaseCrewWidgetView._getCrewWidgetBaseData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.base_crew_view.BaseCrewWidgetView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/base_crew_view.py", 
    "first_line": 130, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.base_crew_view.BaseCrewWidgetView._getEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.base_crew_view.BaseCrewWidgetView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/base_crew_view.py", 
    "first_line": 136, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.base_crew_view.BaseCrewWidgetView._isCrewWidgetButtonBarVisible

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.base_crew_view.BaseCrewWidgetView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/base_crew_view.py", 
    "first_line": 113, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.base_crew_view.BaseCrewWidgetView._onAbout

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.base_crew_view.BaseCrewWidgetView", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/base_crew_view.py", 
    "first_line": 216, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.base_crew_view.BaseCrewWidgetView._onBack

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.base_crew_view.BaseCrewWidgetView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/base_crew_view.py", 
    "first_line": 203, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.base_crew_view.BaseCrewWidgetView._onClose

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.base_crew_view.BaseCrewWidgetView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "params"
    ], 
    "code_flags": 67, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/impl/lobby/crew/base_crew_view.py", 
    "first_line": 200, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.base_crew_view.BaseCrewWidgetView._onEmptySlotAutoSelect

- Kind: method
- Signature: (self, slotIDX)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.base_crew_view.BaseCrewWidgetView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "slotIDX"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/base_crew_view.py", 
    "first_line": 229, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.base_crew_view.BaseCrewWidgetView._onEmptySlotClick

- Kind: method
- Signature: (self, tankmanID, slotIdx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.base_crew_view.BaseCrewWidgetView", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "tankmanID", 
      "slotIdx"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/base_crew_view.py", 
    "first_line": 223, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.base_crew_view.BaseCrewWidgetView._onHangar

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.base_crew_view.BaseCrewWidgetView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/base_crew_view.py", 
    "first_line": 210, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.base_crew_view.BaseCrewWidgetView._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.base_crew_view.BaseCrewWidgetView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 79, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/base_crew_view.py", 
    "first_line": 109, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.impl.lobby.crew.base_crew_view.BaseCrewWidgetView._onTankmanSlotAutoSelect

- Kind: method
- Signature: (self, tankmanInvID, slotIdx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.base_crew_view.BaseCrewWidgetView", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "tankmanInvID", 
      "slotIdx"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/base_crew_view.py", 
    "first_line": 186, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.base_crew_view.BaseCrewWidgetView._onTankmanSlotClick

- Kind: method
- Signature: (self, tankmanInvID, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.base_crew_view.BaseCrewWidgetView", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "tankmanInvID", 
      "_"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/base_crew_view.py", 
    "first_line": 220, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.base_crew_view.BaseCrewWidgetView._onVehicleLockChanged

- Kind: method
- Signature: (self, _, lockReason)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.base_crew_view.BaseCrewWidgetView", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "_", 
      "lockReason"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/base_crew_view.py", 
    "first_line": 235, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.base_crew_view.BaseCrewWidgetView._onWidgetChangeCrewClick

- Kind: method
- Signature: (self, vehicleInvID, slotIdx, currentViewID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.base_crew_view.BaseCrewWidgetView", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "vehicleInvID", 
      "slotIdx", 
      "currentViewID"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/base_crew_view.py", 
    "first_line": 226, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.base_crew_view.BaseCrewWidgetView._onWidgetSlotClick

- Kind: method
- Signature: (self, tankmanInvID, slotIdx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.base_crew_view.BaseCrewWidgetView", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "tankmanInvID", 
      "slotIdx"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/base_crew_view.py", 
    "first_line": 194, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.base_crew_view.BaseCrewWidgetView._setCrewWidget

- Kind: method
- Signature: (self, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.base_crew_view.BaseCrewWidgetView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 75, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/base_crew_view.py", 
    "first_line": 116, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

### gui.impl.lobby.crew.base_crew_view.BaseCrewWidgetView._setWidgets

- Kind: method
- Signature: (self, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.base_crew_view.BaseCrewWidgetView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 75, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/base_crew_view.py", 
    "first_line": 106, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

### gui.impl.lobby.crew.base_crew_view.BaseCrewWidgetView._subscribe

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.base_crew_view.BaseCrewWidgetView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/base_crew_view.py", 
    "first_line": 94, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.base_crew_view.BaseCrewWidgetView._unsubscribe

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.base_crew_view.BaseCrewWidgetView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/base_crew_view.py", 
    "first_line": 98, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.base_crew_view.BaseCrewWidgetView.bringToFront

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.base_crew_view.BaseCrewWidgetView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 3, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/base_crew_view.py", 
    "first_line": 54, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.base_crew_view.BaseCrewWidgetView.crewWidget

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.base_crew_view.BaseCrewWidgetView"
}

### gui.impl.lobby.crew.base_crew_view.BaseCrewWidgetView.onBringToFront

- Kind: method
- Signature: (self, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.base_crew_view.BaseCrewWidgetView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "_"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/base_crew_view.py", 
    "first_line": 47, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.base_crew_view.BaseCrewWidgetView.onPrbEntitySwitched

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.base_crew_view.BaseCrewWidgetView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/base_crew_view.py", 
    "first_line": 232, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.base_crew_view.BaseCrewWidgetView.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.base_crew_view.BaseCrewWidgetView"
}

### gui.impl.lobby.crew.base_crew_view.BaseCrewWidgetView.widgetAutoSelectSlot

- Kind: method
- Signature: (self, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.base_crew_view.BaseCrewWidgetView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 75, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/base_crew_view.py", 
    "first_line": 70, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

### gui.impl.lobby.crew.base_crew_view.CREW_SOUND_OVERLAY_SPACE

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    {
      "name": "name", 
      "type": "__builtin__.str"
    }, 
    {
      "name": "entranceStates", 
      "type": "__builtin__.dict"
    }, 
    {
      "name": "exitStates", 
      "type": "__builtin__.dict"
    }, 
    {
      "name": "persistentSounds", 
      "type": "__builtin__.tuple"
    }, 
    {
      "name": "stoppableSounds", 
      "type": "__builtin__.tuple"
    }, 
    {
      "name": "priorities", 
      "type": "__builtin__.tuple"
    }, 
    {
      "name": "autoStart", 
      "type": "__builtin__.bool"
    }, 
    {
      "name": "enterEvent", 
      "type": "__builtin__.str"
    }, 
    {
      "name": "exitEvent", 
      "type": "__builtin__.str"
    }, 
    {
      "name": "parentSpace", 
      "type": "__builtin__.str"
    }
  ], 
  "class": "sound_gui_manager.CommonSoundSpaceSettings"
}

### gui.impl.lobby.crew.base_crew_view.CREW_SOUND_SPACE

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    {
      "name": "name", 
      "type": "__builtin__.str"
    }, 
    {
      "name": "entranceStates", 
      "type": "__builtin__.dict"
    }, 
    {
      "name": "exitStates", 
      "type": "__builtin__.dict"
    }, 
    {
      "name": "persistentSounds", 
      "type": "__builtin__.tuple"
    }, 
    {
      "name": "stoppableSounds", 
      "type": "__builtin__.tuple"
    }, 
    {
      "name": "priorities", 
      "type": "__builtin__.tuple"
    }, 
    {
      "name": "autoStart", 
      "type": "__builtin__.bool"
    }, 
    {
      "name": "enterEvent", 
      "type": "__builtin__.str"
    }, 
    {
      "name": "exitEvent", 
      "type": "__builtin__.str"
    }, 
    {
      "name": "parentSpace", 
      "type": "__builtin__.NoneType"
    }
  ], 
  "class": "sound_gui_manager.CommonSoundSpaceSettings"
}

### gui.impl.lobby.crew.base_crew_view.IGlobalListener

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

### gui.impl.lobby.crew.base_crew_view.IGlobalListener.onPrbEntitySwitched

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.base_crew_view.IGlobalListener", 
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

### gui.impl.lobby.crew.base_crew_view.IGlobalListener.onPrbEntitySwitching

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.base_crew_view.IGlobalListener", 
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

### gui.impl.lobby.crew.base_crew_view.IGlobalListener.startGlobalListening

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.base_crew_view.IGlobalListener", 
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

### gui.impl.lobby.crew.base_crew_view.IGlobalListener.stopGlobalListening

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.base_crew_view.IGlobalListener", 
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

### gui.impl.lobby.crew.base_crew_view.IS_FROM_ESCAPE_PARAM

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.impl.lobby.crew.base_crew_view.LOCK_REASON

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "ANY_MASK", 
    "BREAKER", 
    "IN_QUEUE", 
    "NONE", 
    "ON_ARENA", 
    "PREBATTLE", 
    "UNIT"
  ], 
  "bases": []
}

### gui.impl.lobby.crew.base_crew_view.NO_SLOT

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### gui.impl.lobby.crew.base_crew_view.NO_TANKMAN

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### gui.impl.lobby.crew.base_crew_view.NO_VEHICLE_ID

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### gui.impl.lobby.crew.base_crew_view.TYPE_CHECKING

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.bool"
}

### gui.impl.lobby.crew.base_crew_view.ViewImpl

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 19, 
  "attribute_names": [
    "_ViewImpl__createAdvancedTooltipContentWindow", 
    "_ViewImpl__createBackportPopOverContent", 
    "_ViewImpl__createSpecialTooltipContentWindow", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_finalize", 
    "_getPopOverLayer", 
    "_onLoading", 
    "createContextMenu", 
    "createContextMenuContent", 
    "createPopOver", 
    "createPopOverContent", 
    "createToolTip", 
    "createToolTipContent", 
    "gui", 
    "prepareBackportPopOverArgs", 
    "prepareBackportTooltipArgs"
  ], 
  "bases": [
    "frameworks.wulf.view.view.View", 
    "helpers.events_handler.EventsHandler", 
    "py2to3.patched_typing.Generic"
  ]
}

### gui.impl.lobby.crew.base_crew_view.ViewImpl._ViewImpl__createAdvancedTooltipContentWindow

- Kind: method
- Signature: (self, event, parentWindow)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.base_crew_view.ViewImpl", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "event", 
      "parentWindow"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_impl.py", 
    "first_line": 213, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.base_crew_view.ViewImpl._ViewImpl__createBackportPopOverContent

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.base_crew_view.ViewImpl", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_impl.py", 
    "first_line": 225, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.base_crew_view.ViewImpl._ViewImpl__createSpecialTooltipContentWindow

- Kind: method
- Signature: (self, event, parentWindow)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.base_crew_view.ViewImpl", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "event", 
      "parentWindow"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_impl.py", 
    "first_line": 191, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.base_crew_view.ViewImpl._finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.base_crew_view.ViewImpl", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_impl.py", 
    "first_line": 50, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.base_crew_view.ViewImpl._getPopOverLayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.base_crew_view.ViewImpl", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_impl.py", 
    "first_line": 183, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.base_crew_view.ViewImpl._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.base_crew_view.ViewImpl", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_impl.py", 
    "first_line": 46, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.impl.lobby.crew.base_crew_view.ViewImpl.createContextMenu

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.base_crew_view.ViewImpl", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_impl.py", 
    "first_line": 161, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.base_crew_view.ViewImpl.createContextMenuContent

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.base_crew_view.ViewImpl", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_impl.py", 
    "first_line": 75, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.base_crew_view.ViewImpl.createPopOver

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.base_crew_view.ViewImpl", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_impl.py", 
    "first_line": 131, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.base_crew_view.ViewImpl.createPopOverContent

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.base_crew_view.ViewImpl", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_impl.py", 
    "first_line": 65, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.base_crew_view.ViewImpl.createToolTip

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.base_crew_view.ViewImpl", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_impl.py", 
    "first_line": 99, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.base_crew_view.ViewImpl.createToolTipContent

- Kind: method
- Signature: (self, event, contentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.base_crew_view.ViewImpl", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "event", 
      "contentID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_impl.py", 
    "first_line": 54, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.base_crew_view.ViewImpl.prepareBackportPopOverArgs

- Kind: method
- Signature: (self, args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.base_crew_view.ViewImpl", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "args"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_impl.py", 
    "first_line": 92, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.base_crew_view.ViewImpl.prepareBackportTooltipArgs

- Kind: method
- Signature: (self, args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.base_crew_view.ViewImpl", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "args"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_impl.py", 
    "first_line": 85, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.base_crew_view.WindowLayer

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 17, 
  "attribute_names": [
    "CURSOR", 
    "FULLSCREEN_WINDOW", 
    "HIDDEN_SERVICE_LAYOUT", 
    "IME", 
    "MARKER", 
    "OVERLAY", 
    "ROOT", 
    "SERVICE_LAYOUT", 
    "SUB_VIEW", 
    "SYSTEM_MESSAGE", 
    "TOOLTIP", 
    "TOP_SUB_VIEW", 
    "TOP_WINDOW", 
    "UNDEFINED", 
    "VIEW", 
    "WAITING", 
    "WINDOW"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### gui.impl.lobby.crew.base_crew_view.g_playerEvents

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 83, 
  "attribute_names": [
    {
      "name": "onPlayerEntityChangeCanceled", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAccountGlobalRatingChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onServerStatsReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onVehicleLockChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onEmptyBattleHintsQueue", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleJoined", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleRosterReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onDisconnected", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onObservedByEnemy", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAccountComponentsSynced", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleLeft", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAccountBecomePlayer", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onHideBattleHint", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onArenaJoinFailure", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onInventoryResync", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onNotification", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onKickedFromArena", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onCollectPrebattleInvites", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleJoinFailure", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAvatarObserverVehicleChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleInvitationAccepted", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onKickedFromUnitsQueue", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onLoadingMilestoneReached", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAvatarReady", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAvatarBecomeNonPlayer", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onVehicleBecomeElite", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAccountShowGUI", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onShowBattleHint", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleInvitationsError", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onTracerReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onOffersResync", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onUILoggingStarted", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onEnqueued", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleInvitesStatus", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPlatformBlueprintsConvertSaleLimits", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onEventNotificationsChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAvatarVehicleLeaveWorld", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onGuiCacheSyncCompleted", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onKickWhileLoginReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onShopResyncStarted", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "crosshairPanelInitialized", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onStatsResync", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onSightPointerEnemySpotted", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onTeamChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onKickedFromPrebattle", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onLoginQueueNumberReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPlayerEntityChanging", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattlesListReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onEnqueueFailure", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onIGRTypeChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAccountBecomeNonPlayer", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onArenaPeriodChange", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onRenewableSubscriptionStatusChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleInvitesChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onRoundFinished", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onVehicleEntityCreated", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onDossiersResync", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrbDispatcherCreated", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "isPlayerEntityChanging", 
      "type": "__builtin__.bool"
    }, 
    {
      "name": "onClientUpdated", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onCenterIsLongDisconnected", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onQueueInfoReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onDequeued", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onArenaListReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onEventsDataChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onConfigModelUpdated", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onArenaCreated", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPMLocksChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleAutoInvitesChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onWeeklyQuestsInfoChange", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onClanMembersListChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onDailyQuestsInfoChange", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onBattleResultsReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onServerReplayEntering", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onShopResync", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onShowDevelopmentInfo", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onUpdateSpecBattlesWindow", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onServerReplayExiting", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAvatarBecomePlayer", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onKickedFromQueue", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onClientSynchronize", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPeripheryRoutingGroupReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleInvitationsChanged", 
      "type": "Event.SafeEvent"
    }
  ], 
  "class": "PlayerEvents._PlayerEvents"
}

### gui.impl.lobby.crew.base_crew_view.getLobbyStateMachine

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/lobby_entry.py", 
    "first_line": 56, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.base_crew_view.isHangarState

- Kind: function
- Signature: (state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "state"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/lobby_state_machine/states.py", 
    "first_line": 56, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.base_crew_view.showChangeCrewMember

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "slotIdx", 
      "vehicleInvID", 
      "parentLayoutID"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/shared/event_dispatcher.py", 
    "first_line": 1089, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.base_crew_view.showPersonalCase

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "tankmanInvID", 
      "tabId", 
      "previousViewID"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "67367", 
      ""
    ], 
    "filename": "scripts/client/gui/shared/event_dispatcher.py", 
    "first_line": 1078, 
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

- gui.impl.lobby.crew.base_crew_view.BaseCrewSoundView — INHERITS → gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- gui.impl.lobby.crew.base_crew_view.BaseCrewSubView — INHERITS → gui.impl.lobby.crew.base_crew_view.BaseCrewSoundView (Runtime class __bases__)
- gui.impl.lobby.crew.base_crew_view.BaseCrewViewModel — DECLARES_METHOD → gui.impl.lobby.crew.base_crew_view.BaseCrewViewModel._initialize (Runtime class dictionary)
- gui.impl.lobby.crew.base_crew_view.BaseCrewViewModel — DECLARES_METHOD → gui.impl.lobby.crew.base_crew_view.BaseCrewViewModel.getBackButtonLabel (Runtime class dictionary)
- gui.impl.lobby.crew.base_crew_view.BaseCrewViewModel — DECLARES_METHOD → gui.impl.lobby.crew.base_crew_view.BaseCrewViewModel.getIsButtonBarVisible (Runtime class dictionary)
- gui.impl.lobby.crew.base_crew_view.BaseCrewViewModel — DECLARES_METHOD → gui.impl.lobby.crew.base_crew_view.BaseCrewViewModel.setBackButtonLabel (Runtime class dictionary)
- gui.impl.lobby.crew.base_crew_view.BaseCrewViewModel — DECLARES_METHOD → gui.impl.lobby.crew.base_crew_view.BaseCrewViewModel.setIsButtonBarVisible (Runtime class dictionary)
- gui.impl.lobby.crew.base_crew_view.BaseCrewViewModel — INHERITS → frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.lobby.crew.base_crew_view.BaseCrewView — DECLARES_METHOD → gui.impl.lobby.crew.base_crew_view.BaseCrewView._fillViewModel (Runtime class dictionary)
- gui.impl.lobby.crew.base_crew_view.BaseCrewView — DECLARES_METHOD → gui.impl.lobby.crew.base_crew_view.BaseCrewView._onLoading (Runtime class dictionary)
- gui.impl.lobby.crew.base_crew_view.BaseCrewView — DECLARES_METHOD → gui.impl.lobby.crew.base_crew_view.BaseCrewView._setBackButtonLabel (Runtime class dictionary)
- gui.impl.lobby.crew.base_crew_view.BaseCrewView — DECLARES_METHOD → gui.impl.lobby.crew.base_crew_view.BaseCrewView._updateViewModel (Runtime class dictionary)
- gui.impl.lobby.crew.base_crew_view.BaseCrewView — INHERITS → gui.impl.lobby.crew.base_crew_view.BaseCrewWidgetView (Runtime class __bases__)
- gui.impl.lobby.crew.base_crew_view.BaseCrewWidgetView — DECLARES_METHOD → gui.impl.lobby.crew.base_crew_view.BaseCrewWidgetView._currentSlotAndTankman (Runtime class dictionary)
- gui.impl.lobby.crew.base_crew_view.BaseCrewWidgetView — DECLARES_METHOD → gui.impl.lobby.crew.base_crew_view.BaseCrewWidgetView._destroySubViews (Runtime class dictionary)
- gui.impl.lobby.crew.base_crew_view.BaseCrewWidgetView — DECLARES_METHOD → gui.impl.lobby.crew.base_crew_view.BaseCrewWidgetView._finalize (Runtime class dictionary)
- gui.impl.lobby.crew.base_crew_view.BaseCrewWidgetView — DECLARES_METHOD → gui.impl.lobby.crew.base_crew_view.BaseCrewWidgetView._findWidgetSlotNextIdx (Runtime class dictionary)
- gui.impl.lobby.crew.base_crew_view.BaseCrewWidgetView — DECLARES_METHOD → gui.impl.lobby.crew.base_crew_view.BaseCrewWidgetView._getAutoSelectWidget (Runtime class dictionary)
- gui.impl.lobby.crew.base_crew_view.BaseCrewWidgetView — DECLARES_METHOD → gui.impl.lobby.crew.base_crew_view.BaseCrewWidgetView._getCrewBySlotIDX (Runtime class dictionary)
- gui.impl.lobby.crew.base_crew_view.BaseCrewWidgetView — DECLARES_METHOD → gui.impl.lobby.crew.base_crew_view.BaseCrewWidgetView._getCrewTankmanIndex (Runtime class dictionary)
- gui.impl.lobby.crew.base_crew_view.BaseCrewWidgetView — DECLARES_METHOD → gui.impl.lobby.crew.base_crew_view.BaseCrewWidgetView._getCrewWidgetBaseData (Runtime class dictionary)
- gui.impl.lobby.crew.base_crew_view.BaseCrewWidgetView — DECLARES_METHOD → gui.impl.lobby.crew.base_crew_view.BaseCrewWidgetView._getEvents (Runtime class dictionary)
- gui.impl.lobby.crew.base_crew_view.BaseCrewWidgetView — DECLARES_METHOD → gui.impl.lobby.crew.base_crew_view.BaseCrewWidgetView._isCrewWidgetButtonBarVisible (Runtime class dictionary)
- gui.impl.lobby.crew.base_crew_view.BaseCrewWidgetView — DECLARES_METHOD → gui.impl.lobby.crew.base_crew_view.BaseCrewWidgetView._onAbout (Runtime class dictionary)
- gui.impl.lobby.crew.base_crew_view.BaseCrewWidgetView — DECLARES_METHOD → gui.impl.lobby.crew.base_crew_view.BaseCrewWidgetView._onBack (Runtime class dictionary)
- gui.impl.lobby.crew.base_crew_view.BaseCrewWidgetView — DECLARES_METHOD → gui.impl.lobby.crew.base_crew_view.BaseCrewWidgetView._onClose (Runtime class dictionary)
- gui.impl.lobby.crew.base_crew_view.BaseCrewWidgetView — DECLARES_METHOD → gui.impl.lobby.crew.base_crew_view.BaseCrewWidgetView._onEmptySlotAutoSelect (Runtime class dictionary)
- gui.impl.lobby.crew.base_crew_view.BaseCrewWidgetView — DECLARES_METHOD → gui.impl.lobby.crew.base_crew_view.BaseCrewWidgetView._onEmptySlotClick (Runtime class dictionary)
- gui.impl.lobby.crew.base_crew_view.BaseCrewWidgetView — DECLARES_METHOD → gui.impl.lobby.crew.base_crew_view.BaseCrewWidgetView._onHangar (Runtime class dictionary)
- gui.impl.lobby.crew.base_crew_view.BaseCrewWidgetView — DECLARES_METHOD → gui.impl.lobby.crew.base_crew_view.BaseCrewWidgetView._onLoading (Runtime class dictionary)
- gui.impl.lobby.crew.base_crew_view.BaseCrewWidgetView — DECLARES_METHOD → gui.impl.lobby.crew.base_crew_view.BaseCrewWidgetView._onTankmanSlotAutoSelect (Runtime class dictionary)
- gui.impl.lobby.crew.base_crew_view.BaseCrewWidgetView — DECLARES_METHOD → gui.impl.lobby.crew.base_crew_view.BaseCrewWidgetView._onTankmanSlotClick (Runtime class dictionary)
- gui.impl.lobby.crew.base_crew_view.BaseCrewWidgetView — DECLARES_METHOD → gui.impl.lobby.crew.base_crew_view.BaseCrewWidgetView._onVehicleLockChanged (Runtime class dictionary)
- gui.impl.lobby.crew.base_crew_view.BaseCrewWidgetView — DECLARES_METHOD → gui.impl.lobby.crew.base_crew_view.BaseCrewWidgetView._onWidgetChangeCrewClick (Runtime class dictionary)
- gui.impl.lobby.crew.base_crew_view.BaseCrewWidgetView — DECLARES_METHOD → gui.impl.lobby.crew.base_crew_view.BaseCrewWidgetView._onWidgetSlotClick (Runtime class dictionary)
- gui.impl.lobby.crew.base_crew_view.BaseCrewWidgetView — DECLARES_METHOD → gui.impl.lobby.crew.base_crew_view.BaseCrewWidgetView._setCrewWidget (Runtime class dictionary)
- gui.impl.lobby.crew.base_crew_view.BaseCrewWidgetView — DECLARES_METHOD → gui.impl.lobby.crew.base_crew_view.BaseCrewWidgetView._setWidgets (Runtime class dictionary)
- gui.impl.lobby.crew.base_crew_view.BaseCrewWidgetView — DECLARES_METHOD → gui.impl.lobby.crew.base_crew_view.BaseCrewWidgetView._subscribe (Runtime class dictionary)
- gui.impl.lobby.crew.base_crew_view.BaseCrewWidgetView — DECLARES_METHOD → gui.impl.lobby.crew.base_crew_view.BaseCrewWidgetView._unsubscribe (Runtime class dictionary)
- gui.impl.lobby.crew.base_crew_view.BaseCrewWidgetView — DECLARES_METHOD → gui.impl.lobby.crew.base_crew_view.BaseCrewWidgetView.bringToFront (Runtime class dictionary)
- gui.impl.lobby.crew.base_crew_view.BaseCrewWidgetView — DECLARES_METHOD → gui.impl.lobby.crew.base_crew_view.BaseCrewWidgetView.onBringToFront (Runtime class dictionary)
- gui.impl.lobby.crew.base_crew_view.BaseCrewWidgetView — DECLARES_METHOD → gui.impl.lobby.crew.base_crew_view.BaseCrewWidgetView.onPrbEntitySwitched (Runtime class dictionary)
- gui.impl.lobby.crew.base_crew_view.BaseCrewWidgetView — DECLARES_METHOD → gui.impl.lobby.crew.base_crew_view.BaseCrewWidgetView.widgetAutoSelectSlot (Runtime class dictionary)
- gui.impl.lobby.crew.base_crew_view.BaseCrewWidgetView — DECLARES_PROPERTY → gui.impl.lobby.crew.base_crew_view.BaseCrewWidgetView.crewWidget (Runtime property descriptor)
- gui.impl.lobby.crew.base_crew_view.BaseCrewWidgetView — DECLARES_PROPERTY → gui.impl.lobby.crew.base_crew_view.BaseCrewWidgetView.viewModel (Runtime property descriptor)
- gui.impl.lobby.crew.base_crew_view.BaseCrewWidgetView — INHERITS → gui.impl.lobby.crew.base_crew_view.BaseCrewSoundView (Runtime class __bases__)
- gui.impl.lobby.crew.base_crew_view.BaseCrewWidgetView — INHERITS → gui.prb_control.entities.listener.IGlobalListener (Runtime class __bases__)
- gui.impl.lobby.crew.base_crew_view.IGlobalListener — DECLARES_METHOD → gui.impl.lobby.crew.base_crew_view.IGlobalListener.onPrbEntitySwitched (Runtime class dictionary)
- gui.impl.lobby.crew.base_crew_view.IGlobalListener — DECLARES_METHOD → gui.impl.lobby.crew.base_crew_view.IGlobalListener.onPrbEntitySwitching (Runtime class dictionary)
- gui.impl.lobby.crew.base_crew_view.IGlobalListener — DECLARES_METHOD → gui.impl.lobby.crew.base_crew_view.IGlobalListener.startGlobalListening (Runtime class dictionary)
- gui.impl.lobby.crew.base_crew_view.IGlobalListener — DECLARES_METHOD → gui.impl.lobby.crew.base_crew_view.IGlobalListener.stopGlobalListening (Runtime class dictionary)
- gui.impl.lobby.crew.base_crew_view.IGlobalListener — INHERITS → gui.prb_control.entities.base.legacy.listener.ILegacyListener (Runtime class __bases__)
- gui.impl.lobby.crew.base_crew_view.IGlobalListener — INHERITS → gui.prb_control.entities.base.listener.IPrbListener (Runtime class __bases__)
- gui.impl.lobby.crew.base_crew_view.IGlobalListener — INHERITS → gui.prb_control.entities.base.pre_queue.listener.IPreQueueListener (Runtime class __bases__)
- gui.impl.lobby.crew.base_crew_view.IGlobalListener — INHERITS → gui.prb_control.entities.base.unit.listener.IStrongholdListener (Runtime class __bases__)
- gui.impl.lobby.crew.base_crew_view.IGlobalListener — INHERITS → gui.prb_control.entities.base.unit.listener.IUnitListener (Runtime class __bases__)
- gui.impl.lobby.crew.base_crew_view.ViewImpl — DECLARES_METHOD → gui.impl.lobby.crew.base_crew_view.ViewImpl._ViewImpl__createAdvancedTooltipContentWindow (Runtime class dictionary)
- gui.impl.lobby.crew.base_crew_view.ViewImpl — DECLARES_METHOD → gui.impl.lobby.crew.base_crew_view.ViewImpl._ViewImpl__createBackportPopOverContent (Runtime class dictionary)
- gui.impl.lobby.crew.base_crew_view.ViewImpl — DECLARES_METHOD → gui.impl.lobby.crew.base_crew_view.ViewImpl._ViewImpl__createSpecialTooltipContentWindow (Runtime class dictionary)
- gui.impl.lobby.crew.base_crew_view.ViewImpl — DECLARES_METHOD → gui.impl.lobby.crew.base_crew_view.ViewImpl._finalize (Runtime class dictionary)
- gui.impl.lobby.crew.base_crew_view.ViewImpl — DECLARES_METHOD → gui.impl.lobby.crew.base_crew_view.ViewImpl._getPopOverLayer (Runtime class dictionary)
- gui.impl.lobby.crew.base_crew_view.ViewImpl — DECLARES_METHOD → gui.impl.lobby.crew.base_crew_view.ViewImpl._onLoading (Runtime class dictionary)
- gui.impl.lobby.crew.base_crew_view.ViewImpl — DECLARES_METHOD → gui.impl.lobby.crew.base_crew_view.ViewImpl.createContextMenu (Runtime class dictionary)
- gui.impl.lobby.crew.base_crew_view.ViewImpl — DECLARES_METHOD → gui.impl.lobby.crew.base_crew_view.ViewImpl.createContextMenuContent (Runtime class dictionary)
- gui.impl.lobby.crew.base_crew_view.ViewImpl — DECLARES_METHOD → gui.impl.lobby.crew.base_crew_view.ViewImpl.createPopOver (Runtime class dictionary)
- gui.impl.lobby.crew.base_crew_view.ViewImpl — DECLARES_METHOD → gui.impl.lobby.crew.base_crew_view.ViewImpl.createPopOverContent (Runtime class dictionary)
- gui.impl.lobby.crew.base_crew_view.ViewImpl — DECLARES_METHOD → gui.impl.lobby.crew.base_crew_view.ViewImpl.createToolTip (Runtime class dictionary)
- gui.impl.lobby.crew.base_crew_view.ViewImpl — DECLARES_METHOD → gui.impl.lobby.crew.base_crew_view.ViewImpl.createToolTipContent (Runtime class dictionary)
- gui.impl.lobby.crew.base_crew_view.ViewImpl — DECLARES_METHOD → gui.impl.lobby.crew.base_crew_view.ViewImpl.prepareBackportPopOverArgs (Runtime class dictionary)
- gui.impl.lobby.crew.base_crew_view.ViewImpl — DECLARES_METHOD → gui.impl.lobby.crew.base_crew_view.ViewImpl.prepareBackportTooltipArgs (Runtime class dictionary)
- gui.impl.lobby.crew.base_crew_view.ViewImpl — INHERITS → frameworks.wulf.view.view.View (Runtime class __bases__)
- gui.impl.lobby.crew.base_crew_view.ViewImpl — INHERITS → helpers.events_handler.EventsHandler (Runtime class __bases__)
- gui.impl.lobby.crew.base_crew_view.ViewImpl — INHERITS → py2to3.patched_typing.Generic (Runtime class __bases__)
- gui.impl.lobby.crew.base_crew_view.WindowLayer — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.impl.lobby.crew.base_crew_view — EXPOSES_RUNTIME_INSTANCE → PlayerEvents._PlayerEvents (Instance found in module global namespace)
- gui.impl.lobby.crew.base_crew_view — EXPOSES_RUNTIME_INSTANCE → sound_gui_manager.CommonSoundSpaceSettings (Instance found in module global namespace)
- gui.impl.lobby.crew.base_crew_view — IMPORTS → gui.shared.event_dispatcher (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:19:33Z | runtime_introspection | Read-only REPL inventory: 81 symbols and 78 relationships.
