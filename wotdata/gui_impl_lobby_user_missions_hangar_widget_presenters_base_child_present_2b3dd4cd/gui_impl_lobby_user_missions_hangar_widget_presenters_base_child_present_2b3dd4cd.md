# gui.impl.lobby.user_missions.hangar_widget.presenters.base_child_presenter runtime API

- Module: gui.impl.lobby.user_missions.hangar_widget.presenters.base_child_presenter
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:24:58Z
- Symbols: 9
- Resources: 0

## Runtime symbols

### gui.impl.lobby.user_missions.hangar_widget.presenters.base_child_presenter

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "IUserMissionWidgetService", 
    "UserMissionChildPresenter", 
    "absolute_import", 
    "dependency"
  ]
}

### gui.impl.lobby.user_missions.hangar_widget.presenters.base_child_presenter.IUserMissionWidgetService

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

### gui.impl.lobby.user_missions.hangar_widget.presenters.base_child_presenter.IUserMissionWidgetService.finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.base_child_presenter.IUserMissionWidgetService"
}

### gui.impl.lobby.user_missions.hangar_widget.presenters.base_child_presenter.IUserMissionWidgetService.getVisibleGroups

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.base_child_presenter.IUserMissionWidgetService"
}

### gui.impl.lobby.user_missions.hangar_widget.presenters.base_child_presenter.IUserMissionWidgetService.isGroupVisible

- Kind: method
- Signature: (self, groupName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.base_child_presenter.IUserMissionWidgetService"
}

### gui.impl.lobby.user_missions.hangar_widget.presenters.base_child_presenter.IUserMissionWidgetService.setGroupVisibility

- Kind: method
- Signature: (self, groupName, isVisible)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.base_child_presenter.IUserMissionWidgetService"
}

### gui.impl.lobby.user_missions.hangar_widget.presenters.base_child_presenter.UserMissionChildPresenter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "GROUP", 
    "_notifyVisibilityChanged", 
    "_widgetService", 
    "isVisible"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.impl.lobby.user_missions.hangar_widget.presenters.base_child_presenter.UserMissionChildPresenter._notifyVisibilityChanged

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.base_child_presenter.UserMissionChildPresenter"
}

### gui.impl.lobby.user_missions.hangar_widget.presenters.base_child_presenter.UserMissionChildPresenter.isVisible

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.base_child_presenter.UserMissionChildPresenter"
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- gui.impl.lobby.user_missions.hangar_widget.presenters.base_child_presenter.IUserMissionWidgetService — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.presenters.base_child_presenter.IUserMissionWidgetService.finalize (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.base_child_presenter.IUserMissionWidgetService — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.presenters.base_child_presenter.IUserMissionWidgetService.getVisibleGroups (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.base_child_presenter.IUserMissionWidgetService — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.presenters.base_child_presenter.IUserMissionWidgetService.isGroupVisible (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.base_child_presenter.IUserMissionWidgetService — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.presenters.base_child_presenter.IUserMissionWidgetService.setGroupVisibility (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.base_child_presenter.IUserMissionWidgetService — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.user_missions.hangar_widget.presenters.base_child_presenter.UserMissionChildPresenter — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.presenters.base_child_presenter.UserMissionChildPresenter._notifyVisibilityChanged (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.base_child_presenter.UserMissionChildPresenter — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.presenters.base_child_presenter.UserMissionChildPresenter.isVisible (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.base_child_presenter.UserMissionChildPresenter — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.user_missions.hangar_widget.presenters.base_child_presenter — IMPORTS → helpers.dependency (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:24:58Z | runtime_introspection | Read-only REPL inventory: 9 symbols and 9 relationships.
