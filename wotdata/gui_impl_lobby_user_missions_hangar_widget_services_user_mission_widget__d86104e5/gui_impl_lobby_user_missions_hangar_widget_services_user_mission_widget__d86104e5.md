# gui.impl.lobby.user_missions.hangar_widget.services.user_mission_widget_service runtime API

- Module: gui.impl.lobby.user_missions.hangar_widget.services.user_mission_widget_service
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:24:17Z
- Symbols: 11
- Resources: 0

## Runtime symbols

### gui.impl.lobby.user_missions.hangar_widget.services.user_mission_widget_service

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "Event", 
    "IUserMissionWidgetService", 
    "UserMissionWidgetService", 
    "absolute_import"
  ]
}

### gui.impl.lobby.user_missions.hangar_widget.services.user_mission_widget_service.IUserMissionWidgetService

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

### gui.impl.lobby.user_missions.hangar_widget.services.user_mission_widget_service.IUserMissionWidgetService.finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.services.user_mission_widget_service.IUserMissionWidgetService", 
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

### gui.impl.lobby.user_missions.hangar_widget.services.user_mission_widget_service.IUserMissionWidgetService.getVisibleGroups

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.services.user_mission_widget_service.IUserMissionWidgetService", 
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

### gui.impl.lobby.user_missions.hangar_widget.services.user_mission_widget_service.IUserMissionWidgetService.isGroupVisible

- Kind: method
- Signature: (self, groupName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.services.user_mission_widget_service.IUserMissionWidgetService", 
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

### gui.impl.lobby.user_missions.hangar_widget.services.user_mission_widget_service.IUserMissionWidgetService.setGroupVisibility

- Kind: method
- Signature: (self, groupName, isVisible)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.services.user_mission_widget_service.IUserMissionWidgetService", 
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

### gui.impl.lobby.user_missions.hangar_widget.services.user_mission_widget_service.UserMissionWidgetService

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "finalize", 
    "getVisibleGroups", 
    "isGroupVisible", 
    "setGroupVisibility"
  ], 
  "bases": [
    "gui.impl.lobby.user_missions.hangar_widget.services.IUserMissionWidgetService"
  ]
}

### gui.impl.lobby.user_missions.hangar_widget.services.user_mission_widget_service.UserMissionWidgetService.finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.services.user_mission_widget_service.UserMissionWidgetService", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/user_missions/hangar_widget/services/user_mission_widget_service.py", 
    "first_line": 31, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hangar_widget.services.user_mission_widget_service.UserMissionWidgetService.getVisibleGroups

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.services.user_mission_widget_service.UserMissionWidgetService", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/user_missions/hangar_widget/services/user_mission_widget_service.py", 
    "first_line": 23, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hangar_widget.services.user_mission_widget_service.UserMissionWidgetService.isGroupVisible

- Kind: method
- Signature: (self, groupName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.services.user_mission_widget_service.UserMissionWidgetService", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "groupName"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/user_missions/hangar_widget/services/user_mission_widget_service.py", 
    "first_line": 27, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hangar_widget.services.user_mission_widget_service.UserMissionWidgetService.setGroupVisibility

- Kind: method
- Signature: (self, groupName, isVisible)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.services.user_mission_widget_service.UserMissionWidgetService", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "groupName", 
      "isVisible"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/user_missions/hangar_widget/services/user_mission_widget_service.py", 
    "first_line": 16, 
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

- gui.impl.lobby.user_missions.hangar_widget.services.user_mission_widget_service.IUserMissionWidgetService — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.services.user_mission_widget_service.IUserMissionWidgetService.finalize (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.services.user_mission_widget_service.IUserMissionWidgetService — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.services.user_mission_widget_service.IUserMissionWidgetService.getVisibleGroups (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.services.user_mission_widget_service.IUserMissionWidgetService — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.services.user_mission_widget_service.IUserMissionWidgetService.isGroupVisible (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.services.user_mission_widget_service.IUserMissionWidgetService — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.services.user_mission_widget_service.IUserMissionWidgetService.setGroupVisibility (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.services.user_mission_widget_service.IUserMissionWidgetService — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.user_missions.hangar_widget.services.user_mission_widget_service.UserMissionWidgetService — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.services.user_mission_widget_service.UserMissionWidgetService.finalize (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.services.user_mission_widget_service.UserMissionWidgetService — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.services.user_mission_widget_service.UserMissionWidgetService.getVisibleGroups (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.services.user_mission_widget_service.UserMissionWidgetService — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.services.user_mission_widget_service.UserMissionWidgetService.isGroupVisible (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.services.user_mission_widget_service.UserMissionWidgetService — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.services.user_mission_widget_service.UserMissionWidgetService.setGroupVisibility (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.services.user_mission_widget_service.UserMissionWidgetService — INHERITS → gui.impl.lobby.user_missions.hangar_widget.services.IUserMissionWidgetService (Runtime class __bases__)
- gui.impl.lobby.user_missions.hangar_widget.services.user_mission_widget_service — IMPORTS → Event (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:24:17Z | runtime_introspection | Read-only REPL inventory: 11 symbols and 11 relationships.
