# gui.impl.lobby.user_missions.hangar_widget.plugins runtime API

- Module: gui.impl.lobby.user_missions.hangar_widget.plugins
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:24:58Z
- Symbols: 18
- Resources: 0

## Runtime symbols

### gui.impl.lobby.user_missions.hangar_widget.plugins

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "BigWorld", 
    "IMissionsContainerService", 
    "IUserMissionPlugin", 
    "absolute_import", 
    "dependency"
  ]
}

### gui.impl.lobby.user_missions.hangar_widget.plugins.IMissionsContainerService

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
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

### gui.impl.lobby.user_missions.hangar_widget.plugins.IMissionsContainerService.finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.plugins.IMissionsContainerService"
}

### gui.impl.lobby.user_missions.hangar_widget.plugins.IMissionsContainerService.getSelectedSlide

- Kind: method
- Signature: (self, sliderId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.plugins.IMissionsContainerService"
}

### gui.impl.lobby.user_missions.hangar_widget.plugins.IMissionsContainerService.getVisiblePlugins

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.plugins.IMissionsContainerService"
}

### gui.impl.lobby.user_missions.hangar_widget.plugins.IMissionsContainerService.isPluginVisible

- Kind: method
- Signature: (self, viewAlias)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.plugins.IMissionsContainerService"
}

### gui.impl.lobby.user_missions.hangar_widget.plugins.IMissionsContainerService.onSlideChanged

- Kind: method
- Signature: (self, selectedSlide)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.plugins.IMissionsContainerService"
}

### gui.impl.lobby.user_missions.hangar_widget.plugins.IMissionsContainerService.setPluginVisibility

- Kind: method
- Signature: (self, viewAlias, visible)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.plugins.IMissionsContainerService"
}

### gui.impl.lobby.user_missions.hangar_widget.plugins.IUserMissionPlugin

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 16, 
  "attribute_names": [
    "_PLUGIN_DESTROY_DELAY", 
    "_missionsContainerService", 
    "_onUpdate", 
    "_pendingDestroyCallbackId", 
    "_performUpdate", 
    "cancelPendingUpdates", 
    "getDependencies", 
    "getPathToResource", 
    "getViewAlias", 
    "isPluginEnabled", 
    "startListening", 
    "stopListening"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.impl.lobby.user_missions.hangar_widget.plugins.IUserMissionPlugin._onUpdate

- Kind: method
- Signature: (cls, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.plugins.IUserMissionPlugin"
}

### gui.impl.lobby.user_missions.hangar_widget.plugins.IUserMissionPlugin._performUpdate

- Kind: method
- Signature: (cls, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.plugins.IUserMissionPlugin"
}

### gui.impl.lobby.user_missions.hangar_widget.plugins.IUserMissionPlugin.cancelPendingUpdates

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.plugins.IUserMissionPlugin"
}

### gui.impl.lobby.user_missions.hangar_widget.plugins.IUserMissionPlugin.getDependencies

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.plugins.IUserMissionPlugin"
}

### gui.impl.lobby.user_missions.hangar_widget.plugins.IUserMissionPlugin.getPathToResource

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.plugins.IUserMissionPlugin"
}

### gui.impl.lobby.user_missions.hangar_widget.plugins.IUserMissionPlugin.getViewAlias

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.plugins.IUserMissionPlugin"
}

### gui.impl.lobby.user_missions.hangar_widget.plugins.IUserMissionPlugin.isPluginEnabled

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.plugins.IUserMissionPlugin"
}

### gui.impl.lobby.user_missions.hangar_widget.plugins.IUserMissionPlugin.startListening

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.plugins.IUserMissionPlugin"
}

### gui.impl.lobby.user_missions.hangar_widget.plugins.IUserMissionPlugin.stopListening

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.plugins.IUserMissionPlugin"
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- gui.impl.lobby.user_missions.hangar_widget.plugins.IMissionsContainerService — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.plugins.IMissionsContainerService.finalize (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.plugins.IMissionsContainerService — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.plugins.IMissionsContainerService.getSelectedSlide (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.plugins.IMissionsContainerService — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.plugins.IMissionsContainerService.getVisiblePlugins (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.plugins.IMissionsContainerService — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.plugins.IMissionsContainerService.isPluginVisible (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.plugins.IMissionsContainerService — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.plugins.IMissionsContainerService.onSlideChanged (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.plugins.IMissionsContainerService — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.plugins.IMissionsContainerService.setPluginVisibility (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.plugins.IMissionsContainerService — INHERITS → gui.prb_control.entities.listener.IGlobalListener (Runtime class __bases__)
- gui.impl.lobby.user_missions.hangar_widget.plugins.IUserMissionPlugin — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.plugins.IUserMissionPlugin._onUpdate (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.plugins.IUserMissionPlugin — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.plugins.IUserMissionPlugin._performUpdate (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.plugins.IUserMissionPlugin — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.plugins.IUserMissionPlugin.cancelPendingUpdates (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.plugins.IUserMissionPlugin — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.plugins.IUserMissionPlugin.getDependencies (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.plugins.IUserMissionPlugin — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.plugins.IUserMissionPlugin.getPathToResource (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.plugins.IUserMissionPlugin — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.plugins.IUserMissionPlugin.getViewAlias (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.plugins.IUserMissionPlugin — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.plugins.IUserMissionPlugin.isPluginEnabled (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.plugins.IUserMissionPlugin — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.plugins.IUserMissionPlugin.startListening (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.plugins.IUserMissionPlugin — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.plugins.IUserMissionPlugin.stopListening (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.plugins.IUserMissionPlugin — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.user_missions.hangar_widget.plugins — IMPORTS → BigWorld (Runtime module namespace reference)
- gui.impl.lobby.user_missions.hangar_widget.plugins — IMPORTS → helpers.dependency (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:24:58Z | runtime_introspection | Read-only REPL inventory: 18 symbols and 19 relationships.
