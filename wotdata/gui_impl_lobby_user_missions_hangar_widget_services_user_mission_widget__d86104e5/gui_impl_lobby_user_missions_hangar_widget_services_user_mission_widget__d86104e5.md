# gui.impl.lobby.user_missions.hangar_widget.services.user_mission_widget_service runtime API

- Module: gui.impl.lobby.user_missions.hangar_widget.services.user_mission_widget_service
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:25:01Z
- Symbols: 11
- Resources: 0

## Runtime symbols

### gui.impl.lobby.user_missions.hangar_widget.services.user_mission_widget_service

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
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
  "attribute_count": 9, 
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
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.services.user_mission_widget_service.IUserMissionWidgetService"
}

### gui.impl.lobby.user_missions.hangar_widget.services.user_mission_widget_service.IUserMissionWidgetService.getVisibleGroups

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.services.user_mission_widget_service.IUserMissionWidgetService"
}

### gui.impl.lobby.user_missions.hangar_widget.services.user_mission_widget_service.IUserMissionWidgetService.isGroupVisible

- Kind: method
- Signature: (self, groupName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.services.user_mission_widget_service.IUserMissionWidgetService"
}

### gui.impl.lobby.user_missions.hangar_widget.services.user_mission_widget_service.IUserMissionWidgetService.setGroupVisibility

- Kind: method
- Signature: (self, groupName, isVisible)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.services.user_mission_widget_service.IUserMissionWidgetService"
}

### gui.impl.lobby.user_missions.hangar_widget.services.user_mission_widget_service.UserMissionWidgetService

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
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
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.services.user_mission_widget_service.UserMissionWidgetService"
}

### gui.impl.lobby.user_missions.hangar_widget.services.user_mission_widget_service.UserMissionWidgetService.getVisibleGroups

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.services.user_mission_widget_service.UserMissionWidgetService"
}

### gui.impl.lobby.user_missions.hangar_widget.services.user_mission_widget_service.UserMissionWidgetService.isGroupVisible

- Kind: method
- Signature: (self, groupName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.services.user_mission_widget_service.UserMissionWidgetService"
}

### gui.impl.lobby.user_missions.hangar_widget.services.user_mission_widget_service.UserMissionWidgetService.setGroupVisibility

- Kind: method
- Signature: (self, groupName, isVisible)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.services.user_mission_widget_service.UserMissionWidgetService"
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

- 2026-12-13T12:25:01Z | runtime_introspection | Read-only REPL inventory: 11 symbols and 11 relationships.
