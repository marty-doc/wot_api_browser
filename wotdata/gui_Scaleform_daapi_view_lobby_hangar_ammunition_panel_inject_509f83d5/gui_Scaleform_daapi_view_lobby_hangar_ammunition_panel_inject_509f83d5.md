# gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel_inject runtime API

- Module: gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel_inject
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:31:28Z
- Symbols: 44
- Resources: 0

## Runtime symbols

### gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel_inject

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
  "attribute_names": [
    "AmmunitionPanelInject", 
    "AmmunitionPanelInjectMeta", 
    "BigWorld", 
    "EVENT_BUS_SCOPE", 
    "HangarAmmunitionPanelView", 
    "IGlobalListener", 
    "IHangarGuiController", 
    "ViewFlags", 
    "absolute_import", 
    "collectAmmunitionPanelView", 
    "dependency", 
    "events", 
    "nextTick"
  ]
}

### gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel_inject.AmmunitionPanelInject

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 16, 
  "attribute_names": [
    "_AmmunitionPanelInject__getInjectViewClass", 
    "_AmmunitionPanelInject__hangarGuiCtrl", 
    "_AmmunitionPanelInject__invalidateInjectView", 
    "_AmmunitionPanelInject__onPanelSectionResized", 
    "_AmmunitionPanelInject__onVehicleChanged", 
    "_AmmunitionPanelInject__recreateInjectView", 
    "_addInjectContentListeners", 
    "_dispose", 
    "_makeInjectView", 
    "_onPopulate", 
    "_populate", 
    "_removeInjectContentListeners", 
    "onHangarSwitchAnimComplete", 
    "onPlayerStateChanged", 
    "onPrbEntitySwitched", 
    "onPrbEntitySwitching"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.meta.AmmunitionPanelInjectMeta.AmmunitionPanelInjectMeta", 
    "gui.prb_control.entities.listener.IGlobalListener"
  ]
}

### gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel_inject.AmmunitionPanelInject._AmmunitionPanelInject__getInjectViewClass

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel_inject.AmmunitionPanelInject", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/hangar/ammunition_panel_inject.py", 
    "first_line": 73, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel_inject.AmmunitionPanelInject._AmmunitionPanelInject__invalidateInjectView

- Kind: method
- Signature: (self, *_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel_inject.AmmunitionPanelInject", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/hangar/ammunition_panel_inject.py", 
    "first_line": 78, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel_inject.AmmunitionPanelInject._AmmunitionPanelInject__onPanelSectionResized

- Kind: method
- Signature: (self, sectionType, offsetX, offsetY, width, height, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel_inject.AmmunitionPanelInject", 
  "signature_details": {
    "arg_count": 6, 
    "argument_names": [
      "self", 
      "sectionType", 
      "offsetX", 
      "offsetY", 
      "width", 
      "height"
    ], 
    "code_flags": 16459, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/hangar/ammunition_panel_inject.py", 
    "first_line": 61, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

### gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel_inject.AmmunitionPanelInject._AmmunitionPanelInject__onVehicleChanged

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel_inject.AmmunitionPanelInject", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/hangar/ammunition_panel_inject.py", 
    "first_line": 70, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel_inject.AmmunitionPanelInject._AmmunitionPanelInject__recreateInjectView

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel_inject.AmmunitionPanelInject", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/hangar/ammunition_panel_inject.py", 
    "first_line": 86, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel_inject.AmmunitionPanelInject._addInjectContentListeners

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel_inject.AmmunitionPanelInject", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/hangar/ammunition_panel_inject.py", 
    "first_line": 50, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel_inject.AmmunitionPanelInject._dispose

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel_inject.AmmunitionPanelInject", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/hangar/ammunition_panel_inject.py", 
    "first_line": 40, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel_inject.AmmunitionPanelInject._makeInjectView

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel_inject.AmmunitionPanelInject", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/hangar/ammunition_panel_inject.py", 
    "first_line": 46, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel_inject.AmmunitionPanelInject._onPopulate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel_inject.AmmunitionPanelInject", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/hangar/ammunition_panel_inject.py", 
    "first_line": 37, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel_inject.AmmunitionPanelInject._populate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel_inject.AmmunitionPanelInject", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/hangar/ammunition_panel_inject.py", 
    "first_line": 31, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel_inject.AmmunitionPanelInject._removeInjectContentListeners

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel_inject.AmmunitionPanelInject", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/hangar/ammunition_panel_inject.py", 
    "first_line": 56, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel_inject.AmmunitionPanelInject.onHangarSwitchAnimComplete

- Kind: method
- Signature: (self, isComplete)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel_inject.AmmunitionPanelInject", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "isComplete"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/hangar/ammunition_panel_inject.py", 
    "first_line": 28, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel_inject.AmmunitionPanelInject.onPlayerStateChanged

- Kind: method
- Signature: (self, entity, roster, accountInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel_inject.AmmunitionPanelInject", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "entity", 
      "roster", 
      "accountInfo"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/hangar/ammunition_panel_inject.py", 
    "first_line": 25, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel_inject.AmmunitionPanelInject.onPrbEntitySwitched

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel_inject.AmmunitionPanelInject", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/hangar/ammunition_panel_inject.py", 
    "first_line": 22, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel_inject.AmmunitionPanelInject.onPrbEntitySwitching

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel_inject.AmmunitionPanelInject", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/hangar/ammunition_panel_inject.py", 
    "first_line": 19, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel_inject.AmmunitionPanelInjectMeta

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "as_clearHelpLayoutS", 
    "as_setHelpLayoutS", 
    "onHangarSwitchAnimComplete"
  ], 
  "bases": [
    "gui.Scaleform.framework.entities.inject_component_adaptor.InjectComponentAdaptor"
  ]
}

### gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel_inject.AmmunitionPanelInjectMeta.as_clearHelpLayoutS

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel_inject.AmmunitionPanelInjectMeta", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/meta/AmmunitionPanelInjectMeta.py", 
    "first_line": 23, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel_inject.AmmunitionPanelInjectMeta.as_setHelpLayoutS

- Kind: method
- Signature: (self, helpLayoutData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel_inject.AmmunitionPanelInjectMeta", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "helpLayoutData"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/meta/AmmunitionPanelInjectMeta.py", 
    "first_line": 15, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel_inject.AmmunitionPanelInjectMeta.onHangarSwitchAnimComplete

- Kind: method
- Signature: (self, isComplete)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel_inject.AmmunitionPanelInjectMeta", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "isComplete"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/meta/AmmunitionPanelInjectMeta.py", 
    "first_line": 11, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel_inject.EVENT_BUS_SCOPE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "ALL", 
    "BATTLE", 
    "DEFAULT", 
    "GLOBAL", 
    "LOBBY", 
    "STATS", 
    "STRONGHOLD"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel_inject.HangarAmmunitionPanelView

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
  "attribute_names": [
    "_HangarAmmunitionPanelView__onEscKeyDown", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_addListeners", 
    "_onChangeSetupIndex", 
    "_onPanelSectionSelected", 
    "_removeListeners", 
    "_settingsCore", 
    "_updateView", 
    "_updateViewModel", 
    "update"
  ], 
  "bases": [
    "gui.impl.lobby.tank_setup.ammunition_panel.base_view.BaseAmmunitionPanelView"
  ]
}

### gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel_inject.HangarAmmunitionPanelView._HangarAmmunitionPanelView__onEscKeyDown

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel_inject.HangarAmmunitionPanelView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/tank_setup/ammunition_panel/hangar_view.py", 
    "first_line": 65, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel_inject.HangarAmmunitionPanelView._addListeners

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel_inject.HangarAmmunitionPanelView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/tank_setup/ammunition_panel/hangar_view.py", 
    "first_line": 32, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel_inject.HangarAmmunitionPanelView._onChangeSetupIndex

- Kind: method
- Signature: (self, args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel_inject.HangarAmmunitionPanelView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "args"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/tank_setup/ammunition_panel/hangar_view.py", 
    "first_line": 57, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel_inject.HangarAmmunitionPanelView._onPanelSectionSelected

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel_inject.HangarAmmunitionPanelView", 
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

### gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel_inject.HangarAmmunitionPanelView._removeListeners

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel_inject.HangarAmmunitionPanelView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/tank_setup/ammunition_panel/hangar_view.py", 
    "first_line": 37, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel_inject.HangarAmmunitionPanelView._updateView

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel_inject.HangarAmmunitionPanelView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/tank_setup/ammunition_panel/hangar_view.py", 
    "first_line": 68, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel_inject.HangarAmmunitionPanelView._updateViewModel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel_inject.HangarAmmunitionPanelView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/tank_setup/ammunition_panel/hangar_view.py", 
    "first_line": 27, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel_inject.HangarAmmunitionPanelView.update

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel_inject.HangarAmmunitionPanelView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "fullUpdate"
    ], 
    "code_flags": 67, 
    "defaults": [
      "True"
    ], 
    "filename": "scripts/client/gui/impl/lobby/tank_setup/ammunition_panel/hangar_view.py", 
    "first_line": 22, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel_inject.IGlobalListener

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

### gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel_inject.IGlobalListener.onPrbEntitySwitched

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel_inject.IGlobalListener", 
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

### gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel_inject.IGlobalListener.onPrbEntitySwitching

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel_inject.IGlobalListener", 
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

### gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel_inject.IGlobalListener.startGlobalListening

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel_inject.IGlobalListener", 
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

### gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel_inject.IGlobalListener.stopGlobalListening

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel_inject.IGlobalListener", 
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

### gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel_inject.IHangarGuiController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "IHangarGuiDynamicEconomics", 
    "IHangarGuiProvidersHolder", 
    "IHangarGuiScaleformController", 
    "IHangarGuiSubSystem", 
    "currentGuiProvider", 
    "dynamicEconomics", 
    "sfController"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

### gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel_inject.IHangarGuiController.currentGuiProvider

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel_inject.IHangarGuiController"
}

### gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel_inject.IHangarGuiController.dynamicEconomics

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel_inject.IHangarGuiController"
}

### gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel_inject.IHangarGuiController.sfController

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel_inject.IHangarGuiController"
}

### gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel_inject.ViewFlags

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

### gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel_inject.ViewFlags.getViewType

- Kind: method
- Signature: (cls, flags)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel_inject.ViewFlags", 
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

### gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel_inject.collectAmmunitionPanelView

- Kind: function
- Signature: (viewAlias)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "viewAlias"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/system_factory.py", 
    "first_line": 834, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel_inject.nextTick

- Kind: function
- Signature: (func)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "func"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client_common/shared_utils/__init__.py", 
    "first_line": 411, 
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

- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel_inject.AmmunitionPanelInjectMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel_inject.AmmunitionPanelInjectMeta.as_clearHelpLayoutS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel_inject.AmmunitionPanelInjectMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel_inject.AmmunitionPanelInjectMeta.as_setHelpLayoutS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel_inject.AmmunitionPanelInjectMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel_inject.AmmunitionPanelInjectMeta.onHangarSwitchAnimComplete (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel_inject.AmmunitionPanelInjectMeta — INHERITS → gui.Scaleform.framework.entities.inject_component_adaptor.InjectComponentAdaptor (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel_inject.AmmunitionPanelInject — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel_inject.AmmunitionPanelInject._AmmunitionPanelInject__getInjectViewClass (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel_inject.AmmunitionPanelInject — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel_inject.AmmunitionPanelInject._AmmunitionPanelInject__invalidateInjectView (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel_inject.AmmunitionPanelInject — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel_inject.AmmunitionPanelInject._AmmunitionPanelInject__onPanelSectionResized (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel_inject.AmmunitionPanelInject — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel_inject.AmmunitionPanelInject._AmmunitionPanelInject__onVehicleChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel_inject.AmmunitionPanelInject — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel_inject.AmmunitionPanelInject._AmmunitionPanelInject__recreateInjectView (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel_inject.AmmunitionPanelInject — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel_inject.AmmunitionPanelInject._addInjectContentListeners (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel_inject.AmmunitionPanelInject — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel_inject.AmmunitionPanelInject._dispose (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel_inject.AmmunitionPanelInject — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel_inject.AmmunitionPanelInject._makeInjectView (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel_inject.AmmunitionPanelInject — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel_inject.AmmunitionPanelInject._onPopulate (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel_inject.AmmunitionPanelInject — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel_inject.AmmunitionPanelInject._populate (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel_inject.AmmunitionPanelInject — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel_inject.AmmunitionPanelInject._removeInjectContentListeners (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel_inject.AmmunitionPanelInject — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel_inject.AmmunitionPanelInject.onHangarSwitchAnimComplete (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel_inject.AmmunitionPanelInject — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel_inject.AmmunitionPanelInject.onPlayerStateChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel_inject.AmmunitionPanelInject — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel_inject.AmmunitionPanelInject.onPrbEntitySwitched (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel_inject.AmmunitionPanelInject — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel_inject.AmmunitionPanelInject.onPrbEntitySwitching (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel_inject.AmmunitionPanelInject — INHERITS → gui.Scaleform.daapi.view.meta.AmmunitionPanelInjectMeta.AmmunitionPanelInjectMeta (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel_inject.AmmunitionPanelInject — INHERITS → gui.prb_control.entities.listener.IGlobalListener (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel_inject.EVENT_BUS_SCOPE — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel_inject.HangarAmmunitionPanelView — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel_inject.HangarAmmunitionPanelView._HangarAmmunitionPanelView__onEscKeyDown (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel_inject.HangarAmmunitionPanelView — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel_inject.HangarAmmunitionPanelView._addListeners (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel_inject.HangarAmmunitionPanelView — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel_inject.HangarAmmunitionPanelView._onChangeSetupIndex (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel_inject.HangarAmmunitionPanelView — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel_inject.HangarAmmunitionPanelView._onPanelSectionSelected (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel_inject.HangarAmmunitionPanelView — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel_inject.HangarAmmunitionPanelView._removeListeners (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel_inject.HangarAmmunitionPanelView — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel_inject.HangarAmmunitionPanelView._updateView (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel_inject.HangarAmmunitionPanelView — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel_inject.HangarAmmunitionPanelView._updateViewModel (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel_inject.HangarAmmunitionPanelView — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel_inject.HangarAmmunitionPanelView.update (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel_inject.HangarAmmunitionPanelView — INHERITS → gui.impl.lobby.tank_setup.ammunition_panel.base_view.BaseAmmunitionPanelView (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel_inject.IGlobalListener — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel_inject.IGlobalListener.onPrbEntitySwitched (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel_inject.IGlobalListener — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel_inject.IGlobalListener.onPrbEntitySwitching (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel_inject.IGlobalListener — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel_inject.IGlobalListener.startGlobalListening (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel_inject.IGlobalListener — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel_inject.IGlobalListener.stopGlobalListening (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel_inject.IGlobalListener — INHERITS → gui.prb_control.entities.base.legacy.listener.ILegacyListener (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel_inject.IGlobalListener — INHERITS → gui.prb_control.entities.base.listener.IPrbListener (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel_inject.IGlobalListener — INHERITS → gui.prb_control.entities.base.pre_queue.listener.IPreQueueListener (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel_inject.IGlobalListener — INHERITS → gui.prb_control.entities.base.unit.listener.IStrongholdListener (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel_inject.IGlobalListener — INHERITS → gui.prb_control.entities.base.unit.listener.IUnitListener (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel_inject.IHangarGuiController — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel_inject.IHangarGuiController.currentGuiProvider (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel_inject.IHangarGuiController — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel_inject.IHangarGuiController.dynamicEconomics (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel_inject.IHangarGuiController — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel_inject.IHangarGuiController.sfController (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel_inject.IHangarGuiController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel_inject.ViewFlags — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel_inject.ViewFlags.getViewType (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel_inject.ViewFlags — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel_inject — IMPORTS → BigWorld (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel_inject — IMPORTS → gui.shared.events (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel_inject — IMPORTS → helpers.dependency (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:31:28Z | runtime_introspection | Read-only REPL inventory: 44 symbols and 49 relationships.
