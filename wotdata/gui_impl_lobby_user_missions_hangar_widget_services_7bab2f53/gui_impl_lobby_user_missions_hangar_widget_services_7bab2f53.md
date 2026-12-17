# gui.impl.lobby.user_missions.hangar_widget.services runtime API

- Module: gui.impl.lobby.user_missions.hangar_widget.services
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:24:14Z
- Symbols: 40
- Resources: 0

## Runtime symbols

### gui.impl.lobby.user_missions.hangar_widget.services

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 15, 
  "attribute_names": [
    "IBattlePassService", 
    "IEventsService", 
    "IGlobalListener", 
    "IMissionsContainerService", 
    "IMissionsService", 
    "IPersonalMissionsService", 
    "IUserMissionWidgetService", 
    "absolute_import", 
    "battle_pass_service", 
    "events_service", 
    "missions_container_service", 
    "missions_service", 
    "service_events", 
    "typing", 
    "user_mission_widget_service"
  ]
}

### gui.impl.lobby.user_missions.hangar_widget.services.IBattlePassService

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "finalize", 
    "isVisible", 
    "onBattlePassChanged", 
    "startListening", 
    "stopListening"
  ], 
  "bases": [
    "gui.prb_control.entities.listener.IGlobalListener"
  ]
}

### gui.impl.lobby.user_missions.hangar_widget.services.IBattlePassService.finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.services.IBattlePassService", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/user_missions/hangar_widget/services/__init__.py", 
    "first_line": 25, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hangar_widget.services.IBattlePassService.isVisible

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.services.IBattlePassService", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/user_missions/hangar_widget/services/__init__.py", 
    "first_line": 22, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hangar_widget.services.IBattlePassService.startListening

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.services.IBattlePassService", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/user_missions/hangar_widget/services/__init__.py", 
    "first_line": 16, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hangar_widget.services.IBattlePassService.stopListening

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.services.IBattlePassService", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/user_missions/hangar_widget/services/__init__.py", 
    "first_line": 19, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hangar_widget.services.IEventsService

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "finalize", 
    "getEntries", 
    "getEntryData", 
    "isAvailable", 
    "onEventsListChanged", 
    "startListening", 
    "stopListening", 
    "updateEntries"
  ], 
  "bases": [
    "gui.prb_control.entities.listener.IGlobalListener"
  ]
}

### gui.impl.lobby.user_missions.hangar_widget.services.IEventsService.finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.services.IEventsService", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/user_missions/hangar_widget/services/__init__.py", 
    "first_line": 47, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hangar_widget.services.IEventsService.getEntries

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.services.IEventsService", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/user_missions/hangar_widget/services/__init__.py", 
    "first_line": 38, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hangar_widget.services.IEventsService.getEntryData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.services.IEventsService", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/user_missions/hangar_widget/services/__init__.py", 
    "first_line": 41, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hangar_widget.services.IEventsService.isAvailable

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.services.IEventsService"
}

### gui.impl.lobby.user_missions.hangar_widget.services.IEventsService.startListening

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.services.IEventsService", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/user_missions/hangar_widget/services/__init__.py", 
    "first_line": 32, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hangar_widget.services.IEventsService.stopListening

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.services.IEventsService", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/user_missions/hangar_widget/services/__init__.py", 
    "first_line": 35, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hangar_widget.services.IEventsService.updateEntries

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.services.IEventsService", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/user_missions/hangar_widget/services/__init__.py", 
    "first_line": 44, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hangar_widget.services.IGlobalListener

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

### gui.impl.lobby.user_missions.hangar_widget.services.IGlobalListener.onPrbEntitySwitched

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.services.IGlobalListener", 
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

### gui.impl.lobby.user_missions.hangar_widget.services.IGlobalListener.onPrbEntitySwitching

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.services.IGlobalListener", 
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

### gui.impl.lobby.user_missions.hangar_widget.services.IGlobalListener.startGlobalListening

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.services.IGlobalListener", 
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

### gui.impl.lobby.user_missions.hangar_widget.services.IGlobalListener.stopGlobalListening

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.services.IGlobalListener", 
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

### gui.impl.lobby.user_missions.hangar_widget.services.IMissionsContainerService

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "finalize", 
    "getSelectedSlide", 
    "getVisiblePlugins", 
    "isPluginVisible", 
    "onHidePlugin", 
    "onShowPlugin", 
    "onSlideChanged", 
    "setPluginVisibility"
  ], 
  "bases": [
    "gui.prb_control.entities.listener.IGlobalListener"
  ]
}

### gui.impl.lobby.user_missions.hangar_widget.services.IMissionsContainerService.finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.services.IMissionsContainerService", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/user_missions/hangar_widget/services/__init__.py", 
    "first_line": 113, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hangar_widget.services.IMissionsContainerService.getSelectedSlide

- Kind: method
- Signature: (self, sliderId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.services.IMissionsContainerService", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "sliderId"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/user_missions/hangar_widget/services/__init__.py", 
    "first_line": 105, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hangar_widget.services.IMissionsContainerService.getVisiblePlugins

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.services.IMissionsContainerService", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/user_missions/hangar_widget/services/__init__.py", 
    "first_line": 97, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hangar_widget.services.IMissionsContainerService.isPluginVisible

- Kind: method
- Signature: (self, viewAlias)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.services.IMissionsContainerService", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "viewAlias"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/user_missions/hangar_widget/services/__init__.py", 
    "first_line": 101, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hangar_widget.services.IMissionsContainerService.onSlideChanged

- Kind: method
- Signature: (self, selectedSlide)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.services.IMissionsContainerService", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "selectedSlide"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/user_missions/hangar_widget/services/__init__.py", 
    "first_line": 109, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hangar_widget.services.IMissionsContainerService.setPluginVisibility

- Kind: method
- Signature: (self, viewAlias, visible)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.services.IMissionsContainerService", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "viewAlias", 
      "visible"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/user_missions/hangar_widget/services/__init__.py", 
    "first_line": 93, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hangar_widget.services.IMissionsService

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "finalize", 
    "isVisible", 
    "onMissionsChanged", 
    "startListening", 
    "stopListening"
  ], 
  "bases": [
    "gui.prb_control.entities.listener.IGlobalListener"
  ]
}

### gui.impl.lobby.user_missions.hangar_widget.services.IMissionsService.finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.services.IMissionsService", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/user_missions/hangar_widget/services/__init__.py", 
    "first_line": 67, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hangar_widget.services.IMissionsService.isVisible

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.services.IMissionsService", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/user_missions/hangar_widget/services/__init__.py", 
    "first_line": 64, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hangar_widget.services.IMissionsService.startListening

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.services.IMissionsService", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/user_missions/hangar_widget/services/__init__.py", 
    "first_line": 58, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hangar_widget.services.IMissionsService.stopListening

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.services.IMissionsService", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/user_missions/hangar_widget/services/__init__.py", 
    "first_line": 61, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hangar_widget.services.IPersonalMissionsService

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "clearWidgetQuestIDMarkedAsNew", 
    "getWidgetQuestIDMarkedAsNew", 
    "onPersonalMissionsChanged", 
    "onServicePMSyncCompleted", 
    "onWidgetQuestIDMarkedAsNew", 
    "setWidgetQuestIDMarkedAsNew"
  ], 
  "bases": [
    "gui.impl.lobby.user_missions.hangar_widget.services.IMissionsService"
  ]
}

### gui.impl.lobby.user_missions.hangar_widget.services.IPersonalMissionsService.clearWidgetQuestIDMarkedAsNew

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.services.IPersonalMissionsService", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/user_missions/hangar_widget/services/__init__.py", 
    "first_line": 76, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hangar_widget.services.IPersonalMissionsService.getWidgetQuestIDMarkedAsNew

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.services.IPersonalMissionsService", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/user_missions/hangar_widget/services/__init__.py", 
    "first_line": 84, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hangar_widget.services.IPersonalMissionsService.setWidgetQuestIDMarkedAsNew

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.services.IPersonalMissionsService", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "questID", 
      "doUpdateWidget"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "True"
    ], 
    "filename": "scripts/client/gui/impl/lobby/user_missions/hangar_widget/services/__init__.py", 
    "first_line": 80, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hangar_widget.services.IUserMissionWidgetService

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "finalize", 
    "getVisibleGroups", 
    "isGroupVisible", 
    "onVisibleGroupsChanged", 
    "setGroupVisibility"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.impl.lobby.user_missions.hangar_widget.services.IUserMissionWidgetService.finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.services.IUserMissionWidgetService", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/user_missions/hangar_widget/services/__init__.py", 
    "first_line": 133, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hangar_widget.services.IUserMissionWidgetService.getVisibleGroups

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.services.IUserMissionWidgetService", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/user_missions/hangar_widget/services/__init__.py", 
    "first_line": 125, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hangar_widget.services.IUserMissionWidgetService.isGroupVisible

- Kind: method
- Signature: (self, groupName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.services.IUserMissionWidgetService", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "groupName"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/user_missions/hangar_widget/services/__init__.py", 
    "first_line": 129, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hangar_widget.services.IUserMissionWidgetService.setGroupVisibility

- Kind: method
- Signature: (self, groupName, isVisible)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.services.IUserMissionWidgetService", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "groupName", 
      "isVisible"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/user_missions/hangar_widget/services/__init__.py", 
    "first_line": 121, 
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

- gui.impl.lobby.user_missions.hangar_widget.services.IBattlePassService — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.services.IBattlePassService.finalize (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.services.IBattlePassService — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.services.IBattlePassService.isVisible (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.services.IBattlePassService — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.services.IBattlePassService.startListening (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.services.IBattlePassService — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.services.IBattlePassService.stopListening (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.services.IBattlePassService — INHERITS → gui.prb_control.entities.listener.IGlobalListener (Runtime class __bases__)
- gui.impl.lobby.user_missions.hangar_widget.services.IEventsService — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.services.IEventsService.finalize (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.services.IEventsService — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.services.IEventsService.getEntries (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.services.IEventsService — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.services.IEventsService.getEntryData (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.services.IEventsService — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.services.IEventsService.startListening (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.services.IEventsService — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.services.IEventsService.stopListening (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.services.IEventsService — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.services.IEventsService.updateEntries (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.services.IEventsService — DECLARES_PROPERTY → gui.impl.lobby.user_missions.hangar_widget.services.IEventsService.isAvailable (Runtime property descriptor)
- gui.impl.lobby.user_missions.hangar_widget.services.IEventsService — INHERITS → gui.prb_control.entities.listener.IGlobalListener (Runtime class __bases__)
- gui.impl.lobby.user_missions.hangar_widget.services.IGlobalListener — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.services.IGlobalListener.onPrbEntitySwitched (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.services.IGlobalListener — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.services.IGlobalListener.onPrbEntitySwitching (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.services.IGlobalListener — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.services.IGlobalListener.startGlobalListening (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.services.IGlobalListener — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.services.IGlobalListener.stopGlobalListening (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.services.IGlobalListener — INHERITS → gui.prb_control.entities.base.legacy.listener.ILegacyListener (Runtime class __bases__)
- gui.impl.lobby.user_missions.hangar_widget.services.IGlobalListener — INHERITS → gui.prb_control.entities.base.listener.IPrbListener (Runtime class __bases__)
- gui.impl.lobby.user_missions.hangar_widget.services.IGlobalListener — INHERITS → gui.prb_control.entities.base.pre_queue.listener.IPreQueueListener (Runtime class __bases__)
- gui.impl.lobby.user_missions.hangar_widget.services.IGlobalListener — INHERITS → gui.prb_control.entities.base.unit.listener.IStrongholdListener (Runtime class __bases__)
- gui.impl.lobby.user_missions.hangar_widget.services.IGlobalListener — INHERITS → gui.prb_control.entities.base.unit.listener.IUnitListener (Runtime class __bases__)
- gui.impl.lobby.user_missions.hangar_widget.services.IMissionsContainerService — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.services.IMissionsContainerService.finalize (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.services.IMissionsContainerService — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.services.IMissionsContainerService.getSelectedSlide (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.services.IMissionsContainerService — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.services.IMissionsContainerService.getVisiblePlugins (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.services.IMissionsContainerService — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.services.IMissionsContainerService.isPluginVisible (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.services.IMissionsContainerService — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.services.IMissionsContainerService.onSlideChanged (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.services.IMissionsContainerService — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.services.IMissionsContainerService.setPluginVisibility (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.services.IMissionsContainerService — INHERITS → gui.prb_control.entities.listener.IGlobalListener (Runtime class __bases__)
- gui.impl.lobby.user_missions.hangar_widget.services.IMissionsService — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.services.IMissionsService.finalize (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.services.IMissionsService — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.services.IMissionsService.isVisible (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.services.IMissionsService — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.services.IMissionsService.startListening (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.services.IMissionsService — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.services.IMissionsService.stopListening (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.services.IMissionsService — INHERITS → gui.prb_control.entities.listener.IGlobalListener (Runtime class __bases__)
- gui.impl.lobby.user_missions.hangar_widget.services.IPersonalMissionsService — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.services.IPersonalMissionsService.clearWidgetQuestIDMarkedAsNew (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.services.IPersonalMissionsService — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.services.IPersonalMissionsService.getWidgetQuestIDMarkedAsNew (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.services.IPersonalMissionsService — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.services.IPersonalMissionsService.setWidgetQuestIDMarkedAsNew (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.services.IPersonalMissionsService — INHERITS → gui.impl.lobby.user_missions.hangar_widget.services.IMissionsService (Runtime class __bases__)
- gui.impl.lobby.user_missions.hangar_widget.services.IUserMissionWidgetService — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.services.IUserMissionWidgetService.finalize (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.services.IUserMissionWidgetService — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.services.IUserMissionWidgetService.getVisibleGroups (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.services.IUserMissionWidgetService — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.services.IUserMissionWidgetService.isGroupVisible (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.services.IUserMissionWidgetService — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.services.IUserMissionWidgetService.setGroupVisibility (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.services.IUserMissionWidgetService — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.user_missions.hangar_widget.services — IMPORTS → gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service (Runtime module namespace reference)
- gui.impl.lobby.user_missions.hangar_widget.services — IMPORTS → gui.impl.lobby.user_missions.hangar_widget.services.events_service (Runtime module namespace reference)
- gui.impl.lobby.user_missions.hangar_widget.services — IMPORTS → gui.impl.lobby.user_missions.hangar_widget.services.missions_container_service (Runtime module namespace reference)
- gui.impl.lobby.user_missions.hangar_widget.services — IMPORTS → gui.impl.lobby.user_missions.hangar_widget.services.missions_service (Runtime module namespace reference)
- gui.impl.lobby.user_missions.hangar_widget.services — IMPORTS → gui.impl.lobby.user_missions.hangar_widget.services.service_events (Runtime module namespace reference)
- gui.impl.lobby.user_missions.hangar_widget.services — IMPORTS → gui.impl.lobby.user_missions.hangar_widget.services.user_mission_widget_service (Runtime module namespace reference)
- gui.impl.lobby.user_missions.hangar_widget.services — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:24:14Z | runtime_introspection | Read-only REPL inventory: 40 symbols and 50 relationships.
