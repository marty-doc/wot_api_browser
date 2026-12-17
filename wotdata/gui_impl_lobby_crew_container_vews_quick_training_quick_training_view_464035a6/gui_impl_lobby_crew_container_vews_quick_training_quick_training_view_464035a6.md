# gui.impl.lobby.crew.container_vews.quick_training.quick_training_view runtime API

- Module: gui.impl.lobby.crew.container_vews.quick_training.quick_training_view
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:19:45Z
- Symbols: 240
- Resources: 0

## Runtime symbols

### gui.impl.lobby.crew.container_vews.quick_training.quick_training_view

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 22, 
  "attribute_names": [
    "BaseCrewWidgetView", 
    "BooksListComponent", 
    "ContainerBase", 
    "FreeXpBookComponent", 
    "LearningResultsComponent", 
    "MentoringLicenseComponent", 
    "NO_TANKMAN", 
    "NO_VEHICLE_ID", 
    "QuickTrainingCrewWidget", 
    "QuickTrainingInteractionController", 
    "QuickTrainingView", 
    "QuickTrainingViewContext", 
    "QuickTrainingViewModel", 
    "R", 
    "SOUNDS", 
    "SoundGroups", 
    "TipsListComponent", 
    "ViewFlags", 
    "ViewSettings", 
    "crewBooksViewedCache", 
    "event_dispatcher", 
    "typing"
  ]
}

### gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.BaseCrewWidgetView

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

### gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.BaseCrewWidgetView._currentSlotAndTankman

- Kind: method
- Signature: (self, tankmanID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.BaseCrewWidgetView", 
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

### gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.BaseCrewWidgetView._destroySubViews

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.BaseCrewWidgetView", 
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

### gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.BaseCrewWidgetView._finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.BaseCrewWidgetView", 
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

### gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.BaseCrewWidgetView._findWidgetSlotNextIdx

- Kind: method
- Signature: (self, tankmanID, slotIDX)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.BaseCrewWidgetView", 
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

### gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.BaseCrewWidgetView._getAutoSelectWidget

- Kind: method
- Signature: (self, tankmanID, slotIDX)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.BaseCrewWidgetView", 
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

### gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.BaseCrewWidgetView._getCrewBySlotIDX

- Kind: method
- Signature: (self, slotIDX)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.BaseCrewWidgetView", 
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

### gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.BaseCrewWidgetView._getCrewTankmanIndex

- Kind: method
- Signature: (self, slotIDX, crew)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.BaseCrewWidgetView", 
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

### gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.BaseCrewWidgetView._getCrewWidgetBaseData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.BaseCrewWidgetView", 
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

### gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.BaseCrewWidgetView._getEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.BaseCrewWidgetView", 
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

### gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.BaseCrewWidgetView._isCrewWidgetButtonBarVisible

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.BaseCrewWidgetView", 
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

### gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.BaseCrewWidgetView._onAbout

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.BaseCrewWidgetView", 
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

### gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.BaseCrewWidgetView._onBack

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.BaseCrewWidgetView", 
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

### gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.BaseCrewWidgetView._onClose

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.BaseCrewWidgetView", 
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

### gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.BaseCrewWidgetView._onEmptySlotAutoSelect

- Kind: method
- Signature: (self, slotIDX)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.BaseCrewWidgetView", 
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

### gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.BaseCrewWidgetView._onEmptySlotClick

- Kind: method
- Signature: (self, tankmanID, slotIdx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.BaseCrewWidgetView", 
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

### gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.BaseCrewWidgetView._onHangar

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.BaseCrewWidgetView", 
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

### gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.BaseCrewWidgetView._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.BaseCrewWidgetView", 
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

### gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.BaseCrewWidgetView._onTankmanSlotAutoSelect

- Kind: method
- Signature: (self, tankmanInvID, slotIdx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.BaseCrewWidgetView", 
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

### gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.BaseCrewWidgetView._onTankmanSlotClick

- Kind: method
- Signature: (self, tankmanInvID, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.BaseCrewWidgetView", 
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

### gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.BaseCrewWidgetView._onVehicleLockChanged

- Kind: method
- Signature: (self, _, lockReason)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.BaseCrewWidgetView", 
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

### gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.BaseCrewWidgetView._onWidgetChangeCrewClick

- Kind: method
- Signature: (self, vehicleInvID, slotIdx, currentViewID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.BaseCrewWidgetView", 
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

### gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.BaseCrewWidgetView._onWidgetSlotClick

- Kind: method
- Signature: (self, tankmanInvID, slotIdx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.BaseCrewWidgetView", 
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

### gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.BaseCrewWidgetView._setCrewWidget

- Kind: method
- Signature: (self, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.BaseCrewWidgetView", 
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

### gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.BaseCrewWidgetView._setWidgets

- Kind: method
- Signature: (self, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.BaseCrewWidgetView", 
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

### gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.BaseCrewWidgetView._subscribe

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.BaseCrewWidgetView", 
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

### gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.BaseCrewWidgetView._unsubscribe

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.BaseCrewWidgetView", 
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

### gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.BaseCrewWidgetView.bringToFront

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.BaseCrewWidgetView", 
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

### gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.BaseCrewWidgetView.crewWidget

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.BaseCrewWidgetView"
}

### gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.BaseCrewWidgetView.onBringToFront

- Kind: method
- Signature: (self, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.BaseCrewWidgetView", 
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

### gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.BaseCrewWidgetView.onPrbEntitySwitched

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.BaseCrewWidgetView", 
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

### gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.BaseCrewWidgetView.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.BaseCrewWidgetView"
}

### gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.BaseCrewWidgetView.widgetAutoSelectSlot

- Kind: method
- Signature: (self, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.BaseCrewWidgetView", 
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

### gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.BooksListComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "_BooksListComponent__fillBookItemModel", 
    "_fillViewModel", 
    "_getEvents", 
    "_getViewModel", 
    "_onBookMouseEnter", 
    "_onBookSelected", 
    "_onBuyBook", 
    "createToolTipContent"
  ], 
  "bases": [
    "gui.impl.lobby.container_views.base.components.ComponentBase"
  ]
}

### gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.BooksListComponent._BooksListComponent__fillBookItemModel

- Kind: method
- Signature: (self, book, rewardBook, hiddenItems, canUseBook, isDisabled, hasError, hasMaxedTankmen)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.BooksListComponent", 
  "signature_details": {
    "arg_count": 8, 
    "argument_names": [
      "self", 
      "book", 
      "rewardBook", 
      "hiddenItems", 
      "canUseBook", 
      "isDisabled", 
      "hasError", 
      "hasMaxedTankmen"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/container_vews/quick_training/components/books_list_component.py", 
    "first_line": 78, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.BooksListComponent._fillViewModel

- Kind: method
- Signature: (self, vm)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.BooksListComponent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vm"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/container_vews/quick_training/components/books_list_component.py", 
    "first_line": 51, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.BooksListComponent._getEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.BooksListComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/container_vews/quick_training/components/books_list_component.py", 
    "first_line": 31, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.BooksListComponent._getViewModel

- Kind: method
- Signature: (self, vm)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.BooksListComponent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vm"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/container_vews/quick_training/components/books_list_component.py", 
    "first_line": 27, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.BooksListComponent._onBookMouseEnter

- Kind: method
- Signature: (self, jsonData, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.BooksListComponent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "jsonData"
    ], 
    "code_flags": 31, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/utils.py", 
    "first_line": 140, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.BooksListComponent._onBookSelected

- Kind: method
- Signature: (self, jsonData, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.BooksListComponent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "jsonData"
    ], 
    "code_flags": 31, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/utils.py", 
    "first_line": 140, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.BooksListComponent._onBuyBook

- Kind: method
- Signature: (self, jsonData, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.BooksListComponent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "jsonData"
    ], 
    "code_flags": 31, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/utils.py", 
    "first_line": 140, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.BooksListComponent.createToolTipContent

- Kind: method
- Signature: (self, event, contentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.BooksListComponent", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "event", 
      "contentID"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/container_vews/quick_training/components/books_list_component.py", 
    "first_line": 21, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.ContainerBase

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 31, 
  "attribute_names": [
    "_ContainerBase__addComponents", 
    "_ContainerBase__callComponentMethod", 
    "_ContainerBase__createIterationController", 
    "_ContainerBase__removeComponents", 
    "_fillViewModel", 
    "_finalize", 
    "_getComponents", 
    "_getContext", 
    "_getInteractionControllerCls", 
    "_initialize", 
    "_onFocus", 
    "_onHidden", 
    "_onLoaded", 
    "_onLoading", 
    "_onReady", 
    "_onShown", 
    "_subscribe", 
    "_swapShowingStates", 
    "_swapStates", 
    "_unsubscribe", 
    "components", 
    "context", 
    "createContextMenu", 
    "createContextMenuContent", 
    "createPopOver", 
    "createPopOverContent", 
    "createToolTip", 
    "createToolTipContent", 
    "interactionCtrl", 
    "lifecycleEvents", 
    "refresh"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.ContainerBase._ContainerBase__addComponents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.ContainerBase", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/container_views/base/components.py", 
    "first_line": 230, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.ContainerBase._ContainerBase__callComponentMethod

- Kind: method
- Signature: (self, method, event, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.ContainerBase", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "method", 
      "event"
    ], 
    "code_flags": 79, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/container_views/base/components.py", 
    "first_line": 240, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.ContainerBase._ContainerBase__createIterationController

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.ContainerBase", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/container_views/base/components.py", 
    "first_line": 261, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.ContainerBase._ContainerBase__removeComponents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.ContainerBase", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/container_views/base/components.py", 
    "first_line": 236, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.ContainerBase._fillViewModel

- Kind: method
- Signature: (self, vm)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.ContainerBase", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vm"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/container_views/base/components.py", 
    "first_line": 129, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.ContainerBase._finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.ContainerBase", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/container_views/base/components.py", 
    "first_line": 158, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.ContainerBase._getComponents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.ContainerBase", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/container_views/base/components.py", 
    "first_line": 121, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.ContainerBase._getContext

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.ContainerBase", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 79, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/container_views/base/components.py", 
    "first_line": 114, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.ContainerBase._getInteractionControllerCls

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.ContainerBase", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/container_views/base/components.py", 
    "first_line": 125, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.ContainerBase._initialize

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.ContainerBase", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 79, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/container_views/base/components.py", 
    "first_line": 146, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.ContainerBase._onFocus

- Kind: method
- Signature: (self, focused)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.ContainerBase", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "focused"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/container_views/base/components.py", 
    "first_line": 190, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.ContainerBase._onHidden

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.ContainerBase", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/container_views/base/components.py", 
    "first_line": 184, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.ContainerBase._onLoaded

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.ContainerBase", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 79, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/container_views/base/components.py", 
    "first_line": 141, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.ContainerBase._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.ContainerBase", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 79, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/container_views/base/components.py", 
    "first_line": 133, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.ContainerBase._onReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.ContainerBase", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/container_views/base/components.py", 
    "first_line": 173, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.ContainerBase._onShown

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.ContainerBase", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/container_views/base/components.py", 
    "first_line": 178, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.ContainerBase._subscribe

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.ContainerBase", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/container_views/base/components.py", 
    "first_line": 221, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.ContainerBase._swapShowingStates

- Kind: method
- Signature: (self, oldStatus, newStatus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.ContainerBase", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "oldStatus", 
      "newStatus"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/container_views/base/components.py", 
    "first_line": 211, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.ContainerBase._swapStates

- Kind: method
- Signature: (self, oldStatus, newStatus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.ContainerBase", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "oldStatus", 
      "newStatus"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/container_views/base/components.py", 
    "first_line": 197, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.ContainerBase._unsubscribe

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.ContainerBase", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/container_views/base/components.py", 
    "first_line": 225, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.ContainerBase.components

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.ContainerBase"
}

### gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.ContainerBase.context

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.ContainerBase"
}

### gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.ContainerBase.createContextMenu

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.ContainerBase", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/container_views/base/components.py", 
    "first_line": 94, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.ContainerBase.createContextMenuContent

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.ContainerBase", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/container_views/base/components.py", 
    "first_line": 103, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.ContainerBase.createPopOver

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.ContainerBase", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/container_views/base/components.py", 
    "first_line": 74, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.ContainerBase.createPopOverContent

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.ContainerBase", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/container_views/base/components.py", 
    "first_line": 83, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.ContainerBase.createToolTip

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.ContainerBase", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/container_views/base/components.py", 
    "first_line": 53, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.ContainerBase.createToolTipContent

- Kind: method
- Signature: (self, event, contentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.ContainerBase", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "event", 
      "contentID"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/container_views/base/components.py", 
    "first_line": 62, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.ContainerBase.interactionCtrl

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.ContainerBase"
}

### gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.ContainerBase.lifecycleEvents

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.ContainerBase"
}

### gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.ContainerBase.refresh

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.ContainerBase", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/container_views/base/components.py", 
    "first_line": 47, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.FreeXpBookComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_fillViewModel", 
    "_getEvents", 
    "_getViewModel", 
    "_onManualInput", 
    "_onSelected", 
    "createToolTipContent"
  ], 
  "bases": [
    "gui.impl.lobby.container_views.base.components.ComponentBase"
  ]
}

### gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.FreeXpBookComponent._fillViewModel

- Kind: method
- Signature: (self, vm)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.FreeXpBookComponent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vm"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/container_vews/quick_training/components/freexp_book_component.py", 
    "first_line": 44, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.FreeXpBookComponent._getEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.FreeXpBookComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/container_vews/quick_training/components/freexp_book_component.py", 
    "first_line": 28, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.FreeXpBookComponent._getViewModel

- Kind: method
- Signature: (self, vm)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.FreeXpBookComponent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vm"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/container_vews/quick_training/components/freexp_book_component.py", 
    "first_line": 24, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.FreeXpBookComponent._onManualInput

- Kind: method
- Signature: (self, jsonData, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.FreeXpBookComponent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "jsonData"
    ], 
    "code_flags": 31, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/utils.py", 
    "first_line": 140, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.FreeXpBookComponent._onSelected

- Kind: method
- Signature: (self, jsonData, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.FreeXpBookComponent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "jsonData"
    ], 
    "code_flags": 31, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/utils.py", 
    "first_line": 140, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.FreeXpBookComponent.createToolTipContent

- Kind: method
- Signature: (self, event, contentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.FreeXpBookComponent", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "event", 
      "contentID"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/container_vews/quick_training/components/freexp_book_component.py", 
    "first_line": 17, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.LearningResultsComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "_fillViewModel", 
    "_getEvents", 
    "_getViewModel"
  ], 
  "bases": [
    "gui.impl.lobby.container_views.base.components.ComponentBase"
  ]
}

### gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.LearningResultsComponent._fillViewModel

- Kind: method
- Signature: (self, vm)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.LearningResultsComponent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vm"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/container_vews/quick_training/components/learning_results_component.py", 
    "first_line": 23, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.LearningResultsComponent._getEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.LearningResultsComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/container_vews/quick_training/components/learning_results_component.py", 
    "first_line": 17, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.LearningResultsComponent._getViewModel

- Kind: method
- Signature: (self, vm)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.LearningResultsComponent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vm"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/container_vews/quick_training/components/learning_results_component.py", 
    "first_line": 13, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.MentoringLicenseComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_fillViewModel", 
    "_getEvents", 
    "_getViewModel", 
    "createToolTipContent"
  ], 
  "bases": [
    "gui.impl.lobby.container_views.base.components.ComponentBase"
  ]
}

### gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.MentoringLicenseComponent._fillViewModel

- Kind: method
- Signature: (self, vm)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.MentoringLicenseComponent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vm"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/container_vews/quick_training/components/mentoring_license_component.py", 
    "first_line": 29, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.MentoringLicenseComponent._getEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.MentoringLicenseComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/container_vews/quick_training/components/mentoring_license_component.py", 
    "first_line": 20, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.MentoringLicenseComponent._getViewModel

- Kind: method
- Signature: (self, vm)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.MentoringLicenseComponent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vm"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/container_vews/quick_training/components/mentoring_license_component.py", 
    "first_line": 16, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.MentoringLicenseComponent.createToolTipContent

- Kind: method
- Signature: (self, event, contentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.MentoringLicenseComponent", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "event", 
      "contentID"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/container_vews/quick_training/components/mentoring_license_component.py", 
    "first_line": 25, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.NO_TANKMAN

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.NO_VEHICLE_ID

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingCrewWidget

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 16, 
  "attribute_names": [
    "_QuickTrainingCrewWidget__updatePossibleSkillsEfficiency", 
    "_QuickTrainingCrewWidget__updatePossibleSkillsViewModel", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_cachePossibleSkillsEfficiency", 
    "_cachePossibleSkillsLevels", 
    "_finalize", 
    "_getLastSkillLevelFormat", 
    "_getTankmanSkillProgress", 
    "_onSlotClick", 
    "_updateButtonsBar", 
    "clearPossibleSkillsLevelCache", 
    "updatePossibleSkillsLevel", 
    "updateVmSlotsData"
  ], 
  "bases": [
    "gui.impl.lobby.crew.widget.crew_widget.CrewWidget"
  ]
}

### gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingCrewWidget._QuickTrainingCrewWidget__updatePossibleSkillsEfficiency

- Kind: method
- Signature: (self, vmSlots)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingCrewWidget", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vmSlots"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/widget/crew_widget.py", 
    "first_line": 754, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingCrewWidget._QuickTrainingCrewWidget__updatePossibleSkillsViewModel

- Kind: method
- Signature: (self, vmSlots)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingCrewWidget", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vmSlots"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/widget/crew_widget.py", 
    "first_line": 768, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingCrewWidget._finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingCrewWidget", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/widget/crew_widget.py", 
    "first_line": 732, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingCrewWidget._getLastSkillLevelFormat

- Kind: method
- Signature: (self, lastSkillLevel)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingCrewWidget", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "lastSkillLevel"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/widget/crew_widget.py", 
    "first_line": 751, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingCrewWidget._getTankmanSkillProgress

- Kind: method
- Signature: (self, tman)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingCrewWidget", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "tman"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/widget/crew_widget.py", 
    "first_line": 748, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingCrewWidget._onSlotClick

- Kind: method
- Signature: (self, args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingCrewWidget", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "args"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/widget/crew_widget.py", 
    "first_line": 741, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingCrewWidget._updateButtonsBar

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingCrewWidget", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "vmButtonsBar", 
      "isCrewEmpty"
    ], 
    "code_flags": 67, 
    "defaults": [
      "True"
    ], 
    "filename": "scripts/client/gui/impl/lobby/crew/widget/crew_widget.py", 
    "first_line": 737, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingCrewWidget.clearPossibleSkillsLevelCache

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingCrewWidget", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/widget/crew_widget.py", 
    "first_line": 715, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingCrewWidget.updatePossibleSkillsLevel

- Kind: method
- Signature: (self, possibleSkillsLevels, skillsEffLevels)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingCrewWidget", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "possibleSkillsLevels", 
      "skillsEffLevels"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/widget/crew_widget.py", 
    "first_line": 723, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingCrewWidget.updateVmSlotsData

- Kind: method
- Signature: (self, vmSlotsList)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingCrewWidget", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vmSlotsList"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/widget/crew_widget.py", 
    "first_line": 719, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingInteractionController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 25, 
  "attribute_names": [
    "_QuickTrainingInteractionController__clearAllSelection", 
    "_QuickTrainingInteractionController__refreshStepperWithAcquiringXp", 
    "_QuickTrainingInteractionController__updatePossibleCrewXp", 
    "_getEvents", 
    "_getEventsProvider", 
    "_onBookMouseEnter", 
    "_onBookSelected", 
    "_onBuyBook", 
    "_onCancel", 
    "_onFreeXpManualInput", 
    "_onFreeXpMouseEnter", 
    "_onFreeXpSelected", 
    "_onFreeXpStepperUpdate", 
    "_onLearn", 
    "_onMentoringClick", 
    "_onPostProgression", 
    "_onServerSettingsChange", 
    "lobbyContext", 
    "onAbout", 
    "onCardMouseLeave", 
    "onChangeTankman", 
    "onEmptyWidgetSlotClick", 
    "onGlobalFreeXpChange", 
    "onGoodiesUpdate", 
    "onInventoryUpdate"
  ], 
  "bases": [
    "gui.impl.lobby.container_views.base.controllers.InteractionController"
  ]
}

### gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingInteractionController._QuickTrainingInteractionController__clearAllSelection

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingInteractionController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/container_vews/quick_training/controller.py", 
    "first_line": 250, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingInteractionController._QuickTrainingInteractionController__refreshStepperWithAcquiringXp

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingInteractionController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/container_vews/quick_training/controller.py", 
    "first_line": 258, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingInteractionController._QuickTrainingInteractionController__updatePossibleCrewXp

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingInteractionController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/container_vews/quick_training/controller.py", 
    "first_line": 254, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingInteractionController._getEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingInteractionController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/container_vews/quick_training/controller.py", 
    "first_line": 52, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingInteractionController._getEventsProvider

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingInteractionController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/container_vews/quick_training/controller.py", 
    "first_line": 48, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingInteractionController._onBookMouseEnter

- Kind: method
- Signature: (self, bookId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingInteractionController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "bookId"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/container_vews/quick_training/controller.py", 
    "first_line": 188, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingInteractionController._onBookSelected

- Kind: method
- Signature: (self, bookId, count)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingInteractionController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "bookId", 
      "count"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/container_vews/quick_training/controller.py", 
    "first_line": 176, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingInteractionController._onBuyBook

- Kind: method
- Signature: (bookId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingInteractionController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "bookId"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/container_vews/quick_training/controller.py", 
    "first_line": 195, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingInteractionController._onCancel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingInteractionController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/container_vews/quick_training/controller.py", 
    "first_line": 233, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingInteractionController._onFreeXpManualInput

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingInteractionController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/container_vews/quick_training/controller.py", 
    "first_line": 171, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingInteractionController._onFreeXpMouseEnter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingInteractionController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/container_vews/quick_training/controller.py", 
    "first_line": 141, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingInteractionController._onFreeXpSelected

- Kind: method
- Signature: (self, isSelected)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingInteractionController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "isSelected"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/container_vews/quick_training/controller.py", 
    "first_line": 148, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingInteractionController._onFreeXpStepperUpdate

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingInteractionController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "data"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/container_vews/quick_training/controller.py", 
    "first_line": 163, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingInteractionController._onLearn

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingInteractionController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/container_vews/quick_training/controller.py", 
    "first_line": 200, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingInteractionController._onMentoringClick

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingInteractionController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/container_vews/quick_training/controller.py", 
    "first_line": 238, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingInteractionController._onPostProgression

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingInteractionController", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/container_vews/quick_training/controller.py", 
    "first_line": 246, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingInteractionController._onServerSettingsChange

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingInteractionController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "diff"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/container_vews/quick_training/controller.py", 
    "first_line": 137, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingInteractionController.onAbout

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingInteractionController", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/container_vews/quick_training/controller.py", 
    "first_line": 127, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingInteractionController.onCardMouseLeave

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingInteractionController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/container_vews/quick_training/controller.py", 
    "first_line": 131, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingInteractionController.onChangeTankman

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingInteractionController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "tankmanID", 
      "slotIdx"
    ], 
    "code_flags": 67, 
    "defaults": [
      "-1", 
      "-1"
    ], 
    "filename": "scripts/client/gui/impl/lobby/crew/container_vews/quick_training/controller.py", 
    "first_line": 117, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingInteractionController.onEmptyWidgetSlotClick

- Kind: method
- Signature: (self, _, slotIdx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingInteractionController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "_", 
      "slotIdx"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/container_vews/quick_training/controller.py", 
    "first_line": 124, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingInteractionController.onGlobalFreeXpChange

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingInteractionController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/container_vews/quick_training/controller.py", 
    "first_line": 112, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingInteractionController.onGoodiesUpdate

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingInteractionController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "diff"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/container_vews/quick_training/controller.py", 
    "first_line": 108, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingInteractionController.onInventoryUpdate

- Kind: method
- Signature: (self, invDiff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingInteractionController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "invDiff"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/container_vews/quick_training/controller.py", 
    "first_line": 69, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingView

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 25, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_fillViewModel", 
    "_getCallbacks", 
    "_getComponents", 
    "_getContext", 
    "_getCrewWidgetBaseData", 
    "_getEvents", 
    "_getInteractionControllerCls", 
    "_goToProfile", 
    "_onAbout", 
    "_onCardMouseLeave", 
    "_onEmptySlotClick", 
    "_onFreeXpChange", 
    "_onGoodiesUpdate", 
    "_onInventoryChange", 
    "_onLoaded", 
    "_onLoading", 
    "_onTankmanSlotAutoSelect", 
    "_onTankmanSlotClick", 
    "onBringToFront", 
    "setSelectedTman", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.lobby.container_views.base.components.ContainerBase", 
    "gui.impl.lobby.crew.base_crew_view.BaseCrewWidgetView"
  ]
}

### gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingView._fillViewModel

- Kind: method
- Signature: (self, vm)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vm"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/container_vews/quick_training/quick_training_view.py", 
    "first_line": 94, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingView._getCallbacks

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/container_vews/quick_training/quick_training_view.py", 
    "first_line": 76, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingView._getComponents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/container_vews/quick_training/quick_training_view.py", 
    "first_line": 43, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingView._getContext

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 79, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/container_vews/quick_training/quick_training_view.py", 
    "first_line": 53, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingView._getCrewWidgetBaseData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/container_vews/quick_training/quick_training_view.py", 
    "first_line": 121, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingView._getEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/container_vews/quick_training/quick_training_view.py", 
    "first_line": 70, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingView._getInteractionControllerCls

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/container_vews/quick_training/quick_training_view.py", 
    "first_line": 61, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingView._goToProfile

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/container_vews/quick_training/quick_training_view.py", 
    "first_line": 150, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingView._onAbout

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/container_vews/quick_training/quick_training_view.py", 
    "first_line": 144, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingView._onCardMouseLeave

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/container_vews/quick_training/quick_training_view.py", 
    "first_line": 147, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingView._onEmptySlotClick

- Kind: method
- Signature: (self, tankmanID, slotIdx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingView", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "tankmanID", 
      "slotIdx"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/container_vews/quick_training/quick_training_view.py", 
    "first_line": 127, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingView._onFreeXpChange

- Kind: method
- Signature: (self, *_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 71, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/container_vews/quick_training/quick_training_view.py", 
    "first_line": 140, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingView._onGoodiesUpdate

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "diff"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/container_vews/quick_training/quick_training_view.py", 
    "first_line": 137, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingView._onInventoryChange

- Kind: method
- Signature: (self, invDiff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "invDiff"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/container_vews/quick_training/quick_training_view.py", 
    "first_line": 134, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingView._onLoaded

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 79, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/container_vews/quick_training/quick_training_view.py", 
    "first_line": 89, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingView._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 79, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/container_vews/quick_training/quick_training_view.py", 
    "first_line": 84, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingView._onTankmanSlotAutoSelect

- Kind: method
- Signature: (self, tankmanID, slotIdx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingView", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "tankmanID", 
      "slotIdx"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/container_vews/quick_training/quick_training_view.py", 
    "first_line": 130, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingView._onTankmanSlotClick

- Kind: method
- Signature: (self, tankmanID, slotIdx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingView", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "tankmanID", 
      "slotIdx"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/container_vews/quick_training/quick_training_view.py", 
    "first_line": 124, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingView.onBringToFront

- Kind: method
- Signature: (self, parentWindow)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "parentWindow"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/container_vews/quick_training/quick_training_view.py", 
    "first_line": 115, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingView.setSelectedTman

- Kind: method
- Signature: (self, tankmanID, slotIdx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingView", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "tankmanID", 
      "slotIdx"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/container_vews/quick_training/quick_training_view.py", 
    "first_line": 157, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingView.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingView"
}

### gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingViewContext

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 48, 
  "attribute_names": [
    "_QuickTrainingViewContext__getComputableFreeXpValue", 
    "_QuickTrainingViewContext__getCrewBooks", 
    "_QuickTrainingViewContext__getCurrentVehicle", 
    "_QuickTrainingViewContext__setInitialCrewProperties", 
    "_QuickTrainingViewContext__updateWithNewTankman", 
    "accountMaxedTankmenCount", 
    "alreadyMaxedTankmanName", 
    "canCrewSelectBook", 
    "canCrewSelectFreeXp", 
    "canCrewSelectPersonalBook", 
    "canCurrentTankmanUseFreeXp", 
    "canCurrentTankmanUseMorePersonalBook", 
    "canCurrentTankmanUsePersonalBook", 
    "crew", 
    "crewBooks", 
    "crewTip", 
    "getAcquiringFreeXpValue", 
    "getPossibleCrewSkillsAndEfficiencies", 
    "hasCrewLowTrainedTman", 
    "hasCrewMaxedTman", 
    "hasCrewUntrainedTman", 
    "hasCurrTmanMaxSkillsEfficiency", 
    "hiddenShopItems", 
    "isAllCrewMaxTrained", 
    "isCurrTmanMaxTrained", 
    "isFullCrew", 
    "isMentoringLicenseEnabled", 
    "isSingleTankman", 
    "lobbyContext", 
    "maxPossibleXpCount", 
    "possibleMaxedTankmanName", 
    "postProgressionXp", 
    "rewardBook", 
    "selection", 
    "slotIdx", 
    "stepper", 
    "update", 
    "updateBooks", 
    "updateOnFreeXpGlobalChange", 
    "updateOnGlobalSync", 
    "updatePossibleCrewState", 
    "vehicle", 
    "vehicleID", 
    "willAllTmenGainMaxXp", 
    "willAnyTmanBeMaxed", 
    "xpConversionDiscount", 
    "xpDefaultConversionRate", 
    "xpDiscountConversionRate"
  ], 
  "bases": [
    "gui.impl.lobby.container_views.base.context.TankmanContext"
  ]
}

### gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingViewContext._QuickTrainingViewContext__getComputableFreeXpValue

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingViewContext", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/container_vews/quick_training/context.py", 
    "first_line": 470, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingViewContext._QuickTrainingViewContext__getCrewBooks

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingViewContext", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/container_vews/quick_training/context.py", 
    "first_line": 480, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingViewContext._QuickTrainingViewContext__getCurrentVehicle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingViewContext", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/container_vews/quick_training/context.py", 
    "first_line": 473, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingViewContext._QuickTrainingViewContext__setInitialCrewProperties

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingViewContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "tankmanId"
    ], 
    "code_flags": 67, 
    "defaults": [
      "-1"
    ], 
    "filename": "scripts/client/gui/impl/lobby/crew/container_vews/quick_training/context.py", 
    "first_line": 486, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingViewContext._QuickTrainingViewContext__updateWithNewTankman

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingViewContext", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/container_vews/quick_training/context.py", 
    "first_line": 531, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingViewContext.accountMaxedTankmenCount

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingViewContext"
}

### gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingViewContext.alreadyMaxedTankmanName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingViewContext"
}

### gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingViewContext.canCrewSelectBook

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingViewContext"
}

### gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingViewContext.canCrewSelectFreeXp

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingViewContext"
}

### gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingViewContext.canCrewSelectPersonalBook

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingViewContext"
}

### gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingViewContext.canCurrentTankmanUseFreeXp

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingViewContext"
}

### gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingViewContext.canCurrentTankmanUseMorePersonalBook

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingViewContext"
}

### gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingViewContext.canCurrentTankmanUsePersonalBook

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingViewContext"
}

### gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingViewContext.crew

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingViewContext"
}

### gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingViewContext.crewBooks

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingViewContext"
}

### gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingViewContext.crewTip

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingViewContext"
}

### gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingViewContext.getAcquiringFreeXpValue

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingViewContext", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/container_vews/quick_training/context.py", 
    "first_line": 381, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingViewContext.getPossibleCrewSkillsAndEfficiencies

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingViewContext", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/container_vews/quick_training/context.py", 
    "first_line": 388, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingViewContext.hasCrewLowTrainedTman

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingViewContext"
}

### gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingViewContext.hasCrewMaxedTman

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingViewContext"
}

### gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingViewContext.hasCrewUntrainedTman

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingViewContext"
}

### gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingViewContext.hasCurrTmanMaxSkillsEfficiency

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingViewContext"
}

### gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingViewContext.hiddenShopItems

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingViewContext"
}

### gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingViewContext.isAllCrewMaxTrained

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingViewContext"
}

### gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingViewContext.isCurrTmanMaxTrained

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingViewContext"
}

### gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingViewContext.isFullCrew

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingViewContext"
}

### gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingViewContext.isMentoringLicenseEnabled

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingViewContext"
}

### gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingViewContext.isSingleTankman

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingViewContext"
}

### gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingViewContext.maxPossibleXpCount

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingViewContext"
}

### gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingViewContext.possibleMaxedTankmanName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingViewContext"
}

### gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingViewContext.postProgressionXp

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingViewContext"
}

### gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingViewContext.rewardBook

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingViewContext"
}

### gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingViewContext.selection

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingViewContext"
}

### gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingViewContext.slotIdx

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingViewContext"
}

### gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingViewContext.stepper

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingViewContext"
}

### gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingViewContext.update

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingViewContext", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "tankmanID", 
      "slotIdx"
    ], 
    "code_flags": 67, 
    "defaults": [
      "-1", 
      "-1"
    ], 
    "filename": "scripts/client/gui/impl/lobby/crew/container_vews/quick_training/context.py", 
    "first_line": 369, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingViewContext.updateBooks

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingViewContext", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/container_vews/quick_training/context.py", 
    "first_line": 409, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingViewContext.updateOnFreeXpGlobalChange

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingViewContext", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/container_vews/quick_training/context.py", 
    "first_line": 395, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingViewContext.updateOnGlobalSync

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingViewContext", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/container_vews/quick_training/context.py", 
    "first_line": 399, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingViewContext.updatePossibleCrewState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingViewContext", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/container_vews/quick_training/context.py", 
    "first_line": 412, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingViewContext.vehicle

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingViewContext"
}

### gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingViewContext.vehicleID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingViewContext"
}

### gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingViewContext.willAllTmenGainMaxXp

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingViewContext"
}

### gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingViewContext.willAnyTmanBeMaxed

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingViewContext"
}

### gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingViewContext.xpConversionDiscount

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingViewContext"
}

### gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingViewContext.xpDefaultConversionRate

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingViewContext"
}

### gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingViewContext.xpDiscountConversionRate

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingViewContext"
}

### gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingViewModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 27, 
  "attribute_names": [
    "_initialize", 
    "books", 
    "freeXp", 
    "getBooksType", 
    "getFreeXpType", 
    "getIsAnyTankmanHasPerkLimit", 
    "getIsCurrentTankmanHasLowEfficiency", 
    "getIsCurrentTankmanHasPerkLimit", 
    "getIsWholeCrewHasPerkLimit", 
    "getLearningResultsType", 
    "getMentoringLicenseType", 
    "getNationName", 
    "getTankmanName", 
    "getTipsType", 
    "getVehicleName", 
    "goToProfile", 
    "learningResults", 
    "mentoringLicense", 
    "mouseLeave", 
    "setIsAnyTankmanHasPerkLimit", 
    "setIsCurrentTankmanHasLowEfficiency", 
    "setIsCurrentTankmanHasPerkLimit", 
    "setIsWholeCrewHasPerkLimit", 
    "setNationName", 
    "setTankmanName", 
    "setVehicleName", 
    "tips"
  ], 
  "bases": [
    "gui.impl.gen.view_models.views.lobby.crew.common.base_crew_view_model.BaseCrewViewModel"
  ]
}

### gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingViewModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingViewModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/crew/quick_training/quick_training_view_model.py", 
    "first_line": 129, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingViewModel.books

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingViewModel"
}

### gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingViewModel.freeXp

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingViewModel"
}

### gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingViewModel.getBooksType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingViewModel", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/crew/quick_training/quick_training_view_model.py", 
    "first_line": 42, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingViewModel.getFreeXpType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingViewModel", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/crew/quick_training/quick_training_view_model.py", 
    "first_line": 33, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingViewModel.getIsAnyTankmanHasPerkLimit

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingViewModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/crew/quick_training/quick_training_view_model.py", 
    "first_line": 105, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingViewModel.getIsCurrentTankmanHasLowEfficiency

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingViewModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/crew/quick_training/quick_training_view_model.py", 
    "first_line": 121, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingViewModel.getIsCurrentTankmanHasPerkLimit

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingViewModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/crew/quick_training/quick_training_view_model.py", 
    "first_line": 113, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingViewModel.getIsWholeCrewHasPerkLimit

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingViewModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/crew/quick_training/quick_training_view_model.py", 
    "first_line": 97, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingViewModel.getLearningResultsType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingViewModel", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/crew/quick_training/quick_training_view_model.py", 
    "first_line": 51, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingViewModel.getMentoringLicenseType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingViewModel", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/crew/quick_training/quick_training_view_model.py", 
    "first_line": 69, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingViewModel.getNationName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingViewModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/crew/quick_training/quick_training_view_model.py", 
    "first_line": 73, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingViewModel.getTankmanName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingViewModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/crew/quick_training/quick_training_view_model.py", 
    "first_line": 89, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingViewModel.getTipsType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingViewModel", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/crew/quick_training/quick_training_view_model.py", 
    "first_line": 60, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingViewModel.getVehicleName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingViewModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/crew/quick_training/quick_training_view_model.py", 
    "first_line": 81, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingViewModel.learningResults

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingViewModel"
}

### gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingViewModel.mentoringLicense

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingViewModel"
}

### gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingViewModel.setIsAnyTankmanHasPerkLimit

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingViewModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/crew/quick_training/quick_training_view_model.py", 
    "first_line": 109, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingViewModel.setIsCurrentTankmanHasLowEfficiency

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingViewModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/crew/quick_training/quick_training_view_model.py", 
    "first_line": 125, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingViewModel.setIsCurrentTankmanHasPerkLimit

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingViewModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/crew/quick_training/quick_training_view_model.py", 
    "first_line": 117, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingViewModel.setIsWholeCrewHasPerkLimit

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingViewModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/crew/quick_training/quick_training_view_model.py", 
    "first_line": 101, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingViewModel.setNationName

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingViewModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/crew/quick_training/quick_training_view_model.py", 
    "first_line": 77, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingViewModel.setTankmanName

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingViewModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/crew/quick_training/quick_training_view_model.py", 
    "first_line": 93, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingViewModel.setVehicleName

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingViewModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/crew/quick_training/quick_training_view_model.py", 
    "first_line": 85, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingViewModel.tips

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingViewModel"
}

### gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.SOUNDS

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 21, 
  "attribute_names": [
    "COMMON_SOUND_SPACE", 
    "CONVERSION_AWARD", 
    "CREW_BOOKS_ENTRANCE", 
    "CREW_CHANGE_ROLE", 
    "CREW_LEARN_CLICK", 
    "CREW_PERK_UPGRADE", 
    "CREW_RESET_PERK_HUGE_LOSS", 
    "CREW_RESET_PERK_NO_LOSS", 
    "CREW_RESET_PERK_SELECTION", 
    "CREW_RESET_PERK_XP_LOSS", 
    "CREW_TANK_CLICK", 
    "CREW_TIPS_ERROR", 
    "CREW_TIPS_NOTIFICATION", 
    "MENTORING_LICENSE_AWARD", 
    "OVERLAY_HANGAR_GENERAL", 
    "OVERLAY_HANGAR_GENERAL_OFF", 
    "OVERLAY_HANGAR_GENERAL_ON", 
    "OVERLAY_SOUND_SPACE", 
    "STATE_PLACE", 
    "STATE_PLACE_BARRAKS", 
    "STATE_PLACE_HANGAR"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.TipsListComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "_TipsListComponent__fillErrorTips", 
    "_fillViewModel", 
    "_getViewModel"
  ], 
  "bases": [
    "gui.impl.lobby.container_views.base.components.ComponentBase"
  ]
}

### gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.TipsListComponent._TipsListComponent__fillErrorTips

- Kind: method
- Signature: (self, tips, playSound)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.TipsListComponent", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "tips", 
      "playSound"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/container_vews/quick_training/components/tips_list_component.py", 
    "first_line": 38, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.TipsListComponent._fillViewModel

- Kind: method
- Signature: (self, vm)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.TipsListComponent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vm"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/container_vews/quick_training/components/tips_list_component.py", 
    "first_line": 21, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.TipsListComponent._getViewModel

- Kind: method
- Signature: (self, vm)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.TipsListComponent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vm"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/container_vews/quick_training/components/tips_list_component.py", 
    "first_line": 17, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.ViewFlags

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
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

### gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.ViewFlags.getViewType

- Kind: method
- Signature: (cls, flags)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.ViewFlags", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "flags"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/gui_constants.py", 
    "first_line": 36, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.ViewSettings

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
  "attribute_names": [
    "_ViewSettings__proxy", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "args", 
    "clear", 
    "flags", 
    "kwargs", 
    "layoutID", 
    "model", 
    "proxy", 
    "sharedLayoutID"
  ], 
  "bases": [
    "py2to3.patched_typing.Generic"
  ]
}

### gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.ViewSettings.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.ViewSettings", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/view.py", 
    "first_line": 98, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.ViewSettings.flags

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.ViewSettings"
}

### gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.ViewSettings.layoutID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.ViewSettings"
}

### gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.ViewSettings.model

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.ViewSettings"
}

### gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.ViewSettings.proxy

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.ViewSettings"
}

### gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.ViewSettings.sharedLayoutID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.ViewSettings"
}

### gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.crewBooksViewedCache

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
    "filename": "scripts/client/gui/impl/auxiliary/crew_books_helper.py", 
    "first_line": 28, 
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

- gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.BaseCrewWidgetView — DECLARES_METHOD → gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.BaseCrewWidgetView._currentSlotAndTankman (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.BaseCrewWidgetView — DECLARES_METHOD → gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.BaseCrewWidgetView._destroySubViews (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.BaseCrewWidgetView — DECLARES_METHOD → gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.BaseCrewWidgetView._finalize (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.BaseCrewWidgetView — DECLARES_METHOD → gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.BaseCrewWidgetView._findWidgetSlotNextIdx (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.BaseCrewWidgetView — DECLARES_METHOD → gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.BaseCrewWidgetView._getAutoSelectWidget (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.BaseCrewWidgetView — DECLARES_METHOD → gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.BaseCrewWidgetView._getCrewBySlotIDX (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.BaseCrewWidgetView — DECLARES_METHOD → gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.BaseCrewWidgetView._getCrewTankmanIndex (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.BaseCrewWidgetView — DECLARES_METHOD → gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.BaseCrewWidgetView._getCrewWidgetBaseData (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.BaseCrewWidgetView — DECLARES_METHOD → gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.BaseCrewWidgetView._getEvents (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.BaseCrewWidgetView — DECLARES_METHOD → gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.BaseCrewWidgetView._isCrewWidgetButtonBarVisible (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.BaseCrewWidgetView — DECLARES_METHOD → gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.BaseCrewWidgetView._onAbout (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.BaseCrewWidgetView — DECLARES_METHOD → gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.BaseCrewWidgetView._onBack (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.BaseCrewWidgetView — DECLARES_METHOD → gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.BaseCrewWidgetView._onClose (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.BaseCrewWidgetView — DECLARES_METHOD → gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.BaseCrewWidgetView._onEmptySlotAutoSelect (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.BaseCrewWidgetView — DECLARES_METHOD → gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.BaseCrewWidgetView._onEmptySlotClick (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.BaseCrewWidgetView — DECLARES_METHOD → gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.BaseCrewWidgetView._onHangar (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.BaseCrewWidgetView — DECLARES_METHOD → gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.BaseCrewWidgetView._onLoading (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.BaseCrewWidgetView — DECLARES_METHOD → gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.BaseCrewWidgetView._onTankmanSlotAutoSelect (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.BaseCrewWidgetView — DECLARES_METHOD → gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.BaseCrewWidgetView._onTankmanSlotClick (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.BaseCrewWidgetView — DECLARES_METHOD → gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.BaseCrewWidgetView._onVehicleLockChanged (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.BaseCrewWidgetView — DECLARES_METHOD → gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.BaseCrewWidgetView._onWidgetChangeCrewClick (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.BaseCrewWidgetView — DECLARES_METHOD → gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.BaseCrewWidgetView._onWidgetSlotClick (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.BaseCrewWidgetView — DECLARES_METHOD → gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.BaseCrewWidgetView._setCrewWidget (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.BaseCrewWidgetView — DECLARES_METHOD → gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.BaseCrewWidgetView._setWidgets (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.BaseCrewWidgetView — DECLARES_METHOD → gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.BaseCrewWidgetView._subscribe (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.BaseCrewWidgetView — DECLARES_METHOD → gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.BaseCrewWidgetView._unsubscribe (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.BaseCrewWidgetView — DECLARES_METHOD → gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.BaseCrewWidgetView.bringToFront (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.BaseCrewWidgetView — DECLARES_METHOD → gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.BaseCrewWidgetView.onBringToFront (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.BaseCrewWidgetView — DECLARES_METHOD → gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.BaseCrewWidgetView.onPrbEntitySwitched (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.BaseCrewWidgetView — DECLARES_METHOD → gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.BaseCrewWidgetView.widgetAutoSelectSlot (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.BaseCrewWidgetView — DECLARES_PROPERTY → gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.BaseCrewWidgetView.crewWidget (Runtime property descriptor)
- gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.BaseCrewWidgetView — DECLARES_PROPERTY → gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.BaseCrewWidgetView.viewModel (Runtime property descriptor)
- gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.BaseCrewWidgetView — INHERITS → gui.impl.lobby.crew.base_crew_view.BaseCrewSoundView (Runtime class __bases__)
- gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.BaseCrewWidgetView — INHERITS → gui.prb_control.entities.listener.IGlobalListener (Runtime class __bases__)
- gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.BooksListComponent — DECLARES_METHOD → gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.BooksListComponent._BooksListComponent__fillBookItemModel (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.BooksListComponent — DECLARES_METHOD → gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.BooksListComponent._fillViewModel (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.BooksListComponent — DECLARES_METHOD → gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.BooksListComponent._getEvents (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.BooksListComponent — DECLARES_METHOD → gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.BooksListComponent._getViewModel (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.BooksListComponent — DECLARES_METHOD → gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.BooksListComponent._onBookMouseEnter (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.BooksListComponent — DECLARES_METHOD → gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.BooksListComponent._onBookSelected (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.BooksListComponent — DECLARES_METHOD → gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.BooksListComponent._onBuyBook (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.BooksListComponent — DECLARES_METHOD → gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.BooksListComponent.createToolTipContent (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.BooksListComponent — INHERITS → gui.impl.lobby.container_views.base.components.ComponentBase (Runtime class __bases__)
- gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.ContainerBase — DECLARES_METHOD → gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.ContainerBase._ContainerBase__addComponents (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.ContainerBase — DECLARES_METHOD → gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.ContainerBase._ContainerBase__callComponentMethod (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.ContainerBase — DECLARES_METHOD → gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.ContainerBase._ContainerBase__createIterationController (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.ContainerBase — DECLARES_METHOD → gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.ContainerBase._ContainerBase__removeComponents (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.ContainerBase — DECLARES_METHOD → gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.ContainerBase._fillViewModel (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.ContainerBase — DECLARES_METHOD → gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.ContainerBase._finalize (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.ContainerBase — DECLARES_METHOD → gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.ContainerBase._getComponents (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.ContainerBase — DECLARES_METHOD → gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.ContainerBase._getContext (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.ContainerBase — DECLARES_METHOD → gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.ContainerBase._getInteractionControllerCls (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.ContainerBase — DECLARES_METHOD → gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.ContainerBase._initialize (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.ContainerBase — DECLARES_METHOD → gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.ContainerBase._onFocus (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.ContainerBase — DECLARES_METHOD → gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.ContainerBase._onHidden (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.ContainerBase — DECLARES_METHOD → gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.ContainerBase._onLoaded (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.ContainerBase — DECLARES_METHOD → gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.ContainerBase._onLoading (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.ContainerBase — DECLARES_METHOD → gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.ContainerBase._onReady (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.ContainerBase — DECLARES_METHOD → gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.ContainerBase._onShown (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.ContainerBase — DECLARES_METHOD → gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.ContainerBase._subscribe (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.ContainerBase — DECLARES_METHOD → gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.ContainerBase._swapShowingStates (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.ContainerBase — DECLARES_METHOD → gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.ContainerBase._swapStates (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.ContainerBase — DECLARES_METHOD → gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.ContainerBase._unsubscribe (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.ContainerBase — DECLARES_METHOD → gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.ContainerBase.createContextMenu (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.ContainerBase — DECLARES_METHOD → gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.ContainerBase.createContextMenuContent (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.ContainerBase — DECLARES_METHOD → gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.ContainerBase.createPopOver (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.ContainerBase — DECLARES_METHOD → gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.ContainerBase.createPopOverContent (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.ContainerBase — DECLARES_METHOD → gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.ContainerBase.createToolTip (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.ContainerBase — DECLARES_METHOD → gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.ContainerBase.createToolTipContent (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.ContainerBase — DECLARES_METHOD → gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.ContainerBase.refresh (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.ContainerBase — DECLARES_PROPERTY → gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.ContainerBase.components (Runtime property descriptor)
- gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.ContainerBase — DECLARES_PROPERTY → gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.ContainerBase.context (Runtime property descriptor)
- gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.ContainerBase — DECLARES_PROPERTY → gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.ContainerBase.interactionCtrl (Runtime property descriptor)
- gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.ContainerBase — DECLARES_PROPERTY → gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.ContainerBase.lifecycleEvents (Runtime property descriptor)
- gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.ContainerBase — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.FreeXpBookComponent — DECLARES_METHOD → gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.FreeXpBookComponent._fillViewModel (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.FreeXpBookComponent — DECLARES_METHOD → gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.FreeXpBookComponent._getEvents (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.FreeXpBookComponent — DECLARES_METHOD → gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.FreeXpBookComponent._getViewModel (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.FreeXpBookComponent — DECLARES_METHOD → gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.FreeXpBookComponent._onManualInput (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.FreeXpBookComponent — DECLARES_METHOD → gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.FreeXpBookComponent._onSelected (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.FreeXpBookComponent — DECLARES_METHOD → gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.FreeXpBookComponent.createToolTipContent (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.FreeXpBookComponent — INHERITS → gui.impl.lobby.container_views.base.components.ComponentBase (Runtime class __bases__)
- gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.LearningResultsComponent — DECLARES_METHOD → gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.LearningResultsComponent._fillViewModel (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.LearningResultsComponent — DECLARES_METHOD → gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.LearningResultsComponent._getEvents (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.LearningResultsComponent — DECLARES_METHOD → gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.LearningResultsComponent._getViewModel (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.LearningResultsComponent — INHERITS → gui.impl.lobby.container_views.base.components.ComponentBase (Runtime class __bases__)
- gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.MentoringLicenseComponent — DECLARES_METHOD → gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.MentoringLicenseComponent._fillViewModel (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.MentoringLicenseComponent — DECLARES_METHOD → gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.MentoringLicenseComponent._getEvents (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.MentoringLicenseComponent — DECLARES_METHOD → gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.MentoringLicenseComponent._getViewModel (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.MentoringLicenseComponent — DECLARES_METHOD → gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.MentoringLicenseComponent.createToolTipContent (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.MentoringLicenseComponent — INHERITS → gui.impl.lobby.container_views.base.components.ComponentBase (Runtime class __bases__)
- gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingCrewWidget — DECLARES_METHOD → gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingCrewWidget._QuickTrainingCrewWidget__updatePossibleSkillsEfficiency (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingCrewWidget — DECLARES_METHOD → gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingCrewWidget._QuickTrainingCrewWidget__updatePossibleSkillsViewModel (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingCrewWidget — DECLARES_METHOD → gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingCrewWidget._finalize (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingCrewWidget — DECLARES_METHOD → gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingCrewWidget._getLastSkillLevelFormat (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingCrewWidget — DECLARES_METHOD → gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingCrewWidget._getTankmanSkillProgress (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingCrewWidget — DECLARES_METHOD → gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingCrewWidget._onSlotClick (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingCrewWidget — DECLARES_METHOD → gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingCrewWidget._updateButtonsBar (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingCrewWidget — DECLARES_METHOD → gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingCrewWidget.clearPossibleSkillsLevelCache (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingCrewWidget — DECLARES_METHOD → gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingCrewWidget.updatePossibleSkillsLevel (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingCrewWidget — DECLARES_METHOD → gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingCrewWidget.updateVmSlotsData (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingCrewWidget — INHERITS → gui.impl.lobby.crew.widget.crew_widget.CrewWidget (Runtime class __bases__)
- gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingInteractionController — DECLARES_METHOD → gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingInteractionController._QuickTrainingInteractionController__clearAllSelection (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingInteractionController — DECLARES_METHOD → gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingInteractionController._QuickTrainingInteractionController__refreshStepperWithAcquiringXp (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingInteractionController — DECLARES_METHOD → gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingInteractionController._QuickTrainingInteractionController__updatePossibleCrewXp (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingInteractionController — DECLARES_METHOD → gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingInteractionController._getEvents (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingInteractionController — DECLARES_METHOD → gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingInteractionController._getEventsProvider (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingInteractionController — DECLARES_METHOD → gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingInteractionController._onBookMouseEnter (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingInteractionController — DECLARES_METHOD → gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingInteractionController._onBookSelected (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingInteractionController — DECLARES_METHOD → gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingInteractionController._onBuyBook (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingInteractionController — DECLARES_METHOD → gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingInteractionController._onCancel (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingInteractionController — DECLARES_METHOD → gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingInteractionController._onFreeXpManualInput (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingInteractionController — DECLARES_METHOD → gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingInteractionController._onFreeXpMouseEnter (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingInteractionController — DECLARES_METHOD → gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingInteractionController._onFreeXpSelected (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingInteractionController — DECLARES_METHOD → gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingInteractionController._onFreeXpStepperUpdate (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingInteractionController — DECLARES_METHOD → gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingInteractionController._onLearn (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingInteractionController — DECLARES_METHOD → gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingInteractionController._onMentoringClick (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingInteractionController — DECLARES_METHOD → gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingInteractionController._onPostProgression (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingInteractionController — DECLARES_METHOD → gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingInteractionController._onServerSettingsChange (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingInteractionController — DECLARES_METHOD → gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingInteractionController.onAbout (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingInteractionController — DECLARES_METHOD → gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingInteractionController.onCardMouseLeave (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingInteractionController — DECLARES_METHOD → gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingInteractionController.onChangeTankman (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingInteractionController — DECLARES_METHOD → gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingInteractionController.onEmptyWidgetSlotClick (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingInteractionController — DECLARES_METHOD → gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingInteractionController.onGlobalFreeXpChange (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingInteractionController — DECLARES_METHOD → gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingInteractionController.onGoodiesUpdate (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingInteractionController — DECLARES_METHOD → gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingInteractionController.onInventoryUpdate (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingInteractionController — INHERITS → gui.impl.lobby.container_views.base.controllers.InteractionController (Runtime class __bases__)
- gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingViewContext — DECLARES_METHOD → gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingViewContext._QuickTrainingViewContext__getComputableFreeXpValue (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingViewContext — DECLARES_METHOD → gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingViewContext._QuickTrainingViewContext__getCrewBooks (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingViewContext — DECLARES_METHOD → gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingViewContext._QuickTrainingViewContext__getCurrentVehicle (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingViewContext — DECLARES_METHOD → gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingViewContext._QuickTrainingViewContext__setInitialCrewProperties (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingViewContext — DECLARES_METHOD → gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingViewContext._QuickTrainingViewContext__updateWithNewTankman (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingViewContext — DECLARES_METHOD → gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingViewContext.getAcquiringFreeXpValue (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingViewContext — DECLARES_METHOD → gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingViewContext.getPossibleCrewSkillsAndEfficiencies (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingViewContext — DECLARES_METHOD → gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingViewContext.update (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingViewContext — DECLARES_METHOD → gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingViewContext.updateBooks (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingViewContext — DECLARES_METHOD → gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingViewContext.updateOnFreeXpGlobalChange (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingViewContext — DECLARES_METHOD → gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingViewContext.updateOnGlobalSync (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingViewContext — DECLARES_METHOD → gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingViewContext.updatePossibleCrewState (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingViewContext — DECLARES_PROPERTY → gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingViewContext.accountMaxedTankmenCount (Runtime property descriptor)
- gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingViewContext — DECLARES_PROPERTY → gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingViewContext.alreadyMaxedTankmanName (Runtime property descriptor)
- gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingViewContext — DECLARES_PROPERTY → gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingViewContext.canCrewSelectBook (Runtime property descriptor)
- gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingViewContext — DECLARES_PROPERTY → gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingViewContext.canCrewSelectFreeXp (Runtime property descriptor)
- gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingViewContext — DECLARES_PROPERTY → gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingViewContext.canCrewSelectPersonalBook (Runtime property descriptor)
- gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingViewContext — DECLARES_PROPERTY → gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingViewContext.canCurrentTankmanUseFreeXp (Runtime property descriptor)
- gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingViewContext — DECLARES_PROPERTY → gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingViewContext.canCurrentTankmanUseMorePersonalBook (Runtime property descriptor)
- gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingViewContext — DECLARES_PROPERTY → gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingViewContext.canCurrentTankmanUsePersonalBook (Runtime property descriptor)
- gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingViewContext — DECLARES_PROPERTY → gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingViewContext.crew (Runtime property descriptor)
- gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingViewContext — DECLARES_PROPERTY → gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingViewContext.crewBooks (Runtime property descriptor)
- gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingViewContext — DECLARES_PROPERTY → gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingViewContext.crewTip (Runtime property descriptor)
- gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingViewContext — DECLARES_PROPERTY → gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingViewContext.hasCrewLowTrainedTman (Runtime property descriptor)
- gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingViewContext — DECLARES_PROPERTY → gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingViewContext.hasCrewMaxedTman (Runtime property descriptor)
- gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingViewContext — DECLARES_PROPERTY → gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingViewContext.hasCrewUntrainedTman (Runtime property descriptor)
- gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingViewContext — DECLARES_PROPERTY → gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingViewContext.hasCurrTmanMaxSkillsEfficiency (Runtime property descriptor)
- gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingViewContext — DECLARES_PROPERTY → gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingViewContext.hiddenShopItems (Runtime property descriptor)
- gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingViewContext — DECLARES_PROPERTY → gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingViewContext.isAllCrewMaxTrained (Runtime property descriptor)
- gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingViewContext — DECLARES_PROPERTY → gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingViewContext.isCurrTmanMaxTrained (Runtime property descriptor)
- gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingViewContext — DECLARES_PROPERTY → gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingViewContext.isFullCrew (Runtime property descriptor)
- gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingViewContext — DECLARES_PROPERTY → gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingViewContext.isMentoringLicenseEnabled (Runtime property descriptor)
- gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingViewContext — DECLARES_PROPERTY → gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingViewContext.isSingleTankman (Runtime property descriptor)
- gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingViewContext — DECLARES_PROPERTY → gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingViewContext.maxPossibleXpCount (Runtime property descriptor)
- gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingViewContext — DECLARES_PROPERTY → gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingViewContext.possibleMaxedTankmanName (Runtime property descriptor)
- gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingViewContext — DECLARES_PROPERTY → gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingViewContext.postProgressionXp (Runtime property descriptor)
- gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingViewContext — DECLARES_PROPERTY → gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingViewContext.rewardBook (Runtime property descriptor)
- gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingViewContext — DECLARES_PROPERTY → gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingViewContext.selection (Runtime property descriptor)
- gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingViewContext — DECLARES_PROPERTY → gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingViewContext.slotIdx (Runtime property descriptor)
- gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingViewContext — DECLARES_PROPERTY → gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingViewContext.stepper (Runtime property descriptor)
- gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingViewContext — DECLARES_PROPERTY → gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingViewContext.vehicle (Runtime property descriptor)
- gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingViewContext — DECLARES_PROPERTY → gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingViewContext.vehicleID (Runtime property descriptor)
- gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingViewContext — DECLARES_PROPERTY → gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingViewContext.willAllTmenGainMaxXp (Runtime property descriptor)
- gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingViewContext — DECLARES_PROPERTY → gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingViewContext.willAnyTmanBeMaxed (Runtime property descriptor)
- gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingViewContext — DECLARES_PROPERTY → gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingViewContext.xpConversionDiscount (Runtime property descriptor)
- gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingViewContext — DECLARES_PROPERTY → gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingViewContext.xpDefaultConversionRate (Runtime property descriptor)
- gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingViewContext — DECLARES_PROPERTY → gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingViewContext.xpDiscountConversionRate (Runtime property descriptor)
- gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingViewContext — INHERITS → gui.impl.lobby.container_views.base.context.TankmanContext (Runtime class __bases__)
- gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingViewModel — DECLARES_METHOD → gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingViewModel._initialize (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingViewModel — DECLARES_METHOD → gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingViewModel.getBooksType (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingViewModel — DECLARES_METHOD → gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingViewModel.getFreeXpType (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingViewModel — DECLARES_METHOD → gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingViewModel.getIsAnyTankmanHasPerkLimit (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingViewModel — DECLARES_METHOD → gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingViewModel.getIsCurrentTankmanHasLowEfficiency (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingViewModel — DECLARES_METHOD → gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingViewModel.getIsCurrentTankmanHasPerkLimit (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingViewModel — DECLARES_METHOD → gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingViewModel.getIsWholeCrewHasPerkLimit (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingViewModel — DECLARES_METHOD → gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingViewModel.getLearningResultsType (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingViewModel — DECLARES_METHOD → gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingViewModel.getMentoringLicenseType (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingViewModel — DECLARES_METHOD → gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingViewModel.getNationName (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingViewModel — DECLARES_METHOD → gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingViewModel.getTankmanName (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingViewModel — DECLARES_METHOD → gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingViewModel.getTipsType (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingViewModel — DECLARES_METHOD → gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingViewModel.getVehicleName (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingViewModel — DECLARES_METHOD → gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingViewModel.setIsAnyTankmanHasPerkLimit (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingViewModel — DECLARES_METHOD → gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingViewModel.setIsCurrentTankmanHasLowEfficiency (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingViewModel — DECLARES_METHOD → gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingViewModel.setIsCurrentTankmanHasPerkLimit (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingViewModel — DECLARES_METHOD → gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingViewModel.setIsWholeCrewHasPerkLimit (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingViewModel — DECLARES_METHOD → gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingViewModel.setNationName (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingViewModel — DECLARES_METHOD → gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingViewModel.setTankmanName (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingViewModel — DECLARES_METHOD → gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingViewModel.setVehicleName (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingViewModel — DECLARES_PROPERTY → gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingViewModel.books (Runtime property descriptor)
- gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingViewModel — DECLARES_PROPERTY → gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingViewModel.freeXp (Runtime property descriptor)
- gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingViewModel — DECLARES_PROPERTY → gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingViewModel.learningResults (Runtime property descriptor)
- gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingViewModel — DECLARES_PROPERTY → gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingViewModel.mentoringLicense (Runtime property descriptor)
- gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingViewModel — DECLARES_PROPERTY → gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingViewModel.tips (Runtime property descriptor)
- gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingViewModel — INHERITS → gui.impl.gen.view_models.views.lobby.crew.common.base_crew_view_model.BaseCrewViewModel (Runtime class __bases__)
- gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingView — DECLARES_METHOD → gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingView._fillViewModel (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingView — DECLARES_METHOD → gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingView._getCallbacks (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingView — DECLARES_METHOD → gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingView._getComponents (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingView — DECLARES_METHOD → gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingView._getContext (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingView — DECLARES_METHOD → gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingView._getCrewWidgetBaseData (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingView — DECLARES_METHOD → gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingView._getEvents (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingView — DECLARES_METHOD → gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingView._getInteractionControllerCls (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingView — DECLARES_METHOD → gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingView._goToProfile (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingView — DECLARES_METHOD → gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingView._onAbout (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingView — DECLARES_METHOD → gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingView._onCardMouseLeave (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingView — DECLARES_METHOD → gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingView._onEmptySlotClick (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingView — DECLARES_METHOD → gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingView._onFreeXpChange (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingView — DECLARES_METHOD → gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingView._onGoodiesUpdate (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingView — DECLARES_METHOD → gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingView._onInventoryChange (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingView — DECLARES_METHOD → gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingView._onLoaded (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingView — DECLARES_METHOD → gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingView._onLoading (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingView — DECLARES_METHOD → gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingView._onTankmanSlotAutoSelect (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingView — DECLARES_METHOD → gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingView._onTankmanSlotClick (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingView — DECLARES_METHOD → gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingView.onBringToFront (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingView — DECLARES_METHOD → gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingView.setSelectedTman (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingView — DECLARES_PROPERTY → gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingView.viewModel (Runtime property descriptor)
- gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingView — INHERITS → gui.impl.lobby.container_views.base.components.ContainerBase (Runtime class __bases__)
- gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingView — INHERITS → gui.impl.lobby.crew.base_crew_view.BaseCrewWidgetView (Runtime class __bases__)
- gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.SOUNDS — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.TipsListComponent — DECLARES_METHOD → gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.TipsListComponent._TipsListComponent__fillErrorTips (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.TipsListComponent — DECLARES_METHOD → gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.TipsListComponent._fillViewModel (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.TipsListComponent — DECLARES_METHOD → gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.TipsListComponent._getViewModel (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.TipsListComponent — INHERITS → gui.impl.lobby.container_views.base.components.ComponentBase (Runtime class __bases__)
- gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.ViewFlags — DECLARES_METHOD → gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.ViewFlags.getViewType (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.ViewFlags — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.ViewSettings — DECLARES_METHOD → gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.ViewSettings.clear (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.ViewSettings — DECLARES_PROPERTY → gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.ViewSettings.flags (Runtime property descriptor)
- gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.ViewSettings — DECLARES_PROPERTY → gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.ViewSettings.layoutID (Runtime property descriptor)
- gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.ViewSettings — DECLARES_PROPERTY → gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.ViewSettings.model (Runtime property descriptor)
- gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.ViewSettings — DECLARES_PROPERTY → gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.ViewSettings.proxy (Runtime property descriptor)
- gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.ViewSettings — DECLARES_PROPERTY → gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.ViewSettings.sharedLayoutID (Runtime property descriptor)
- gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.ViewSettings — INHERITS → py2to3.patched_typing.Generic (Runtime class __bases__)
- gui.impl.lobby.crew.container_vews.quick_training.quick_training_view — IMPORTS → SoundGroups (Runtime module namespace reference)
- gui.impl.lobby.crew.container_vews.quick_training.quick_training_view — IMPORTS → gui.shared.event_dispatcher (Runtime module namespace reference)
- gui.impl.lobby.crew.container_vews.quick_training.quick_training_view — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:19:45Z | runtime_introspection | Read-only REPL inventory: 240 symbols and 241 relationships.
