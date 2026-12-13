# gui.impl.lobby.crew.tooltips.veh_cmp_skills_tooltip runtime API

- Module: gui.impl.lobby.crew.tooltips.veh_cmp_skills_tooltip
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:23:45Z
- Symbols: 39
- Resources: 0

## Runtime symbols

### gui.impl.lobby.crew.tooltips.veh_cmp_skills_tooltip

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
  "attribute_names": [
    "ALL_SKILLS_BY_ROLE_TYPE", 
    "R", 
    "SkillsByRole", 
    "VehCmpSkillsTooltip", 
    "VehCmpSkillsTooltipModel", 
    "ViewImpl", 
    "ViewSettings"
  ]
}

### gui.impl.lobby.crew.tooltips.veh_cmp_skills_tooltip.ALL_SKILLS_BY_ROLE_TYPE

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    {
      "name": "_OrderedDict__hardroot", 
      "type": "BWAutoImport._Link"
    }, 
    {
      "name": "_OrderedDict__root", 
      "type": "__builtin__.weakproxy"
    }, 
    {
      "name": "_OrderedDict__map", 
      "type": "__builtin__.dict"
    }
  ], 
  "class": "BWAutoImport.OrderedDict"
}

### gui.impl.lobby.crew.tooltips.veh_cmp_skills_tooltip.SkillsByRole

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "_initialize", 
    "getRole", 
    "getSkills", 
    "getSkillsType", 
    "setRole", 
    "setSkills"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

### gui.impl.lobby.crew.tooltips.veh_cmp_skills_tooltip.SkillsByRole._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tooltips.veh_cmp_skills_tooltip.SkillsByRole"
}

### gui.impl.lobby.crew.tooltips.veh_cmp_skills_tooltip.SkillsByRole.getRole

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tooltips.veh_cmp_skills_tooltip.SkillsByRole"
}

### gui.impl.lobby.crew.tooltips.veh_cmp_skills_tooltip.SkillsByRole.getSkills

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tooltips.veh_cmp_skills_tooltip.SkillsByRole"
}

### gui.impl.lobby.crew.tooltips.veh_cmp_skills_tooltip.SkillsByRole.getSkillsType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tooltips.veh_cmp_skills_tooltip.SkillsByRole"
}

### gui.impl.lobby.crew.tooltips.veh_cmp_skills_tooltip.SkillsByRole.setRole

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tooltips.veh_cmp_skills_tooltip.SkillsByRole"
}

### gui.impl.lobby.crew.tooltips.veh_cmp_skills_tooltip.SkillsByRole.setSkills

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tooltips.veh_cmp_skills_tooltip.SkillsByRole"
}

### gui.impl.lobby.crew.tooltips.veh_cmp_skills_tooltip.VehCmpSkillsTooltip

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_onLoading", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_impl.ViewImpl"
  ]
}

### gui.impl.lobby.crew.tooltips.veh_cmp_skills_tooltip.VehCmpSkillsTooltip._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tooltips.veh_cmp_skills_tooltip.VehCmpSkillsTooltip"
}

### gui.impl.lobby.crew.tooltips.veh_cmp_skills_tooltip.VehCmpSkillsTooltip.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.tooltips.veh_cmp_skills_tooltip.VehCmpSkillsTooltip"
}

### gui.impl.lobby.crew.tooltips.veh_cmp_skills_tooltip.VehCmpSkillsTooltipModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "_initialize", 
    "getSkills", 
    "getSkillsType", 
    "setSkills"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

### gui.impl.lobby.crew.tooltips.veh_cmp_skills_tooltip.VehCmpSkillsTooltipModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tooltips.veh_cmp_skills_tooltip.VehCmpSkillsTooltipModel"
}

### gui.impl.lobby.crew.tooltips.veh_cmp_skills_tooltip.VehCmpSkillsTooltipModel.getSkills

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tooltips.veh_cmp_skills_tooltip.VehCmpSkillsTooltipModel"
}

### gui.impl.lobby.crew.tooltips.veh_cmp_skills_tooltip.VehCmpSkillsTooltipModel.getSkillsType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tooltips.veh_cmp_skills_tooltip.VehCmpSkillsTooltipModel"
}

### gui.impl.lobby.crew.tooltips.veh_cmp_skills_tooltip.VehCmpSkillsTooltipModel.setSkills

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tooltips.veh_cmp_skills_tooltip.VehCmpSkillsTooltipModel"
}

### gui.impl.lobby.crew.tooltips.veh_cmp_skills_tooltip.ViewImpl

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 23, 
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

### gui.impl.lobby.crew.tooltips.veh_cmp_skills_tooltip.ViewImpl._ViewImpl__createAdvancedTooltipContentWindow

- Kind: method
- Signature: (self, event, parentWindow)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tooltips.veh_cmp_skills_tooltip.ViewImpl"
}

### gui.impl.lobby.crew.tooltips.veh_cmp_skills_tooltip.ViewImpl._ViewImpl__createBackportPopOverContent

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tooltips.veh_cmp_skills_tooltip.ViewImpl"
}

### gui.impl.lobby.crew.tooltips.veh_cmp_skills_tooltip.ViewImpl._ViewImpl__createSpecialTooltipContentWindow

- Kind: method
- Signature: (self, event, parentWindow)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tooltips.veh_cmp_skills_tooltip.ViewImpl"
}

### gui.impl.lobby.crew.tooltips.veh_cmp_skills_tooltip.ViewImpl._finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tooltips.veh_cmp_skills_tooltip.ViewImpl"
}

### gui.impl.lobby.crew.tooltips.veh_cmp_skills_tooltip.ViewImpl._getPopOverLayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tooltips.veh_cmp_skills_tooltip.ViewImpl"
}

### gui.impl.lobby.crew.tooltips.veh_cmp_skills_tooltip.ViewImpl._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tooltips.veh_cmp_skills_tooltip.ViewImpl"
}

### gui.impl.lobby.crew.tooltips.veh_cmp_skills_tooltip.ViewImpl.createContextMenu

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tooltips.veh_cmp_skills_tooltip.ViewImpl"
}

### gui.impl.lobby.crew.tooltips.veh_cmp_skills_tooltip.ViewImpl.createContextMenuContent

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tooltips.veh_cmp_skills_tooltip.ViewImpl"
}

### gui.impl.lobby.crew.tooltips.veh_cmp_skills_tooltip.ViewImpl.createPopOver

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tooltips.veh_cmp_skills_tooltip.ViewImpl"
}

### gui.impl.lobby.crew.tooltips.veh_cmp_skills_tooltip.ViewImpl.createPopOverContent

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tooltips.veh_cmp_skills_tooltip.ViewImpl"
}

### gui.impl.lobby.crew.tooltips.veh_cmp_skills_tooltip.ViewImpl.createToolTip

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tooltips.veh_cmp_skills_tooltip.ViewImpl"
}

### gui.impl.lobby.crew.tooltips.veh_cmp_skills_tooltip.ViewImpl.createToolTipContent

- Kind: method
- Signature: (self, event, contentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tooltips.veh_cmp_skills_tooltip.ViewImpl"
}

### gui.impl.lobby.crew.tooltips.veh_cmp_skills_tooltip.ViewImpl.prepareBackportPopOverArgs

- Kind: method
- Signature: (self, args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tooltips.veh_cmp_skills_tooltip.ViewImpl"
}

### gui.impl.lobby.crew.tooltips.veh_cmp_skills_tooltip.ViewImpl.prepareBackportTooltipArgs

- Kind: method
- Signature: (self, args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tooltips.veh_cmp_skills_tooltip.ViewImpl"
}

### gui.impl.lobby.crew.tooltips.veh_cmp_skills_tooltip.ViewSettings

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 18, 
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

### gui.impl.lobby.crew.tooltips.veh_cmp_skills_tooltip.ViewSettings.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tooltips.veh_cmp_skills_tooltip.ViewSettings"
}

### gui.impl.lobby.crew.tooltips.veh_cmp_skills_tooltip.ViewSettings.flags

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.crew.tooltips.veh_cmp_skills_tooltip.ViewSettings"
}

### gui.impl.lobby.crew.tooltips.veh_cmp_skills_tooltip.ViewSettings.layoutID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.crew.tooltips.veh_cmp_skills_tooltip.ViewSettings"
}

### gui.impl.lobby.crew.tooltips.veh_cmp_skills_tooltip.ViewSettings.model

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.crew.tooltips.veh_cmp_skills_tooltip.ViewSettings"
}

### gui.impl.lobby.crew.tooltips.veh_cmp_skills_tooltip.ViewSettings.proxy

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.tooltips.veh_cmp_skills_tooltip.ViewSettings"
}

### gui.impl.lobby.crew.tooltips.veh_cmp_skills_tooltip.ViewSettings.sharedLayoutID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.crew.tooltips.veh_cmp_skills_tooltip.ViewSettings"
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- gui.impl.lobby.crew.tooltips.veh_cmp_skills_tooltip.SkillsByRole — DECLARES_METHOD → gui.impl.lobby.crew.tooltips.veh_cmp_skills_tooltip.SkillsByRole._initialize (Runtime class dictionary)
- gui.impl.lobby.crew.tooltips.veh_cmp_skills_tooltip.SkillsByRole — DECLARES_METHOD → gui.impl.lobby.crew.tooltips.veh_cmp_skills_tooltip.SkillsByRole.getRole (Runtime class dictionary)
- gui.impl.lobby.crew.tooltips.veh_cmp_skills_tooltip.SkillsByRole — DECLARES_METHOD → gui.impl.lobby.crew.tooltips.veh_cmp_skills_tooltip.SkillsByRole.getSkills (Runtime class dictionary)
- gui.impl.lobby.crew.tooltips.veh_cmp_skills_tooltip.SkillsByRole — DECLARES_METHOD → gui.impl.lobby.crew.tooltips.veh_cmp_skills_tooltip.SkillsByRole.getSkillsType (Runtime class dictionary)
- gui.impl.lobby.crew.tooltips.veh_cmp_skills_tooltip.SkillsByRole — DECLARES_METHOD → gui.impl.lobby.crew.tooltips.veh_cmp_skills_tooltip.SkillsByRole.setRole (Runtime class dictionary)
- gui.impl.lobby.crew.tooltips.veh_cmp_skills_tooltip.SkillsByRole — DECLARES_METHOD → gui.impl.lobby.crew.tooltips.veh_cmp_skills_tooltip.SkillsByRole.setSkills (Runtime class dictionary)
- gui.impl.lobby.crew.tooltips.veh_cmp_skills_tooltip.SkillsByRole — INHERITS → frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.lobby.crew.tooltips.veh_cmp_skills_tooltip.VehCmpSkillsTooltipModel — DECLARES_METHOD → gui.impl.lobby.crew.tooltips.veh_cmp_skills_tooltip.VehCmpSkillsTooltipModel._initialize (Runtime class dictionary)
- gui.impl.lobby.crew.tooltips.veh_cmp_skills_tooltip.VehCmpSkillsTooltipModel — DECLARES_METHOD → gui.impl.lobby.crew.tooltips.veh_cmp_skills_tooltip.VehCmpSkillsTooltipModel.getSkills (Runtime class dictionary)
- gui.impl.lobby.crew.tooltips.veh_cmp_skills_tooltip.VehCmpSkillsTooltipModel — DECLARES_METHOD → gui.impl.lobby.crew.tooltips.veh_cmp_skills_tooltip.VehCmpSkillsTooltipModel.getSkillsType (Runtime class dictionary)
- gui.impl.lobby.crew.tooltips.veh_cmp_skills_tooltip.VehCmpSkillsTooltipModel — DECLARES_METHOD → gui.impl.lobby.crew.tooltips.veh_cmp_skills_tooltip.VehCmpSkillsTooltipModel.setSkills (Runtime class dictionary)
- gui.impl.lobby.crew.tooltips.veh_cmp_skills_tooltip.VehCmpSkillsTooltipModel — INHERITS → frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.lobby.crew.tooltips.veh_cmp_skills_tooltip.VehCmpSkillsTooltip — DECLARES_METHOD → gui.impl.lobby.crew.tooltips.veh_cmp_skills_tooltip.VehCmpSkillsTooltip._onLoading (Runtime class dictionary)
- gui.impl.lobby.crew.tooltips.veh_cmp_skills_tooltip.VehCmpSkillsTooltip — DECLARES_PROPERTY → gui.impl.lobby.crew.tooltips.veh_cmp_skills_tooltip.VehCmpSkillsTooltip.viewModel (Runtime property descriptor)
- gui.impl.lobby.crew.tooltips.veh_cmp_skills_tooltip.VehCmpSkillsTooltip — INHERITS → gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- gui.impl.lobby.crew.tooltips.veh_cmp_skills_tooltip.ViewImpl — DECLARES_METHOD → gui.impl.lobby.crew.tooltips.veh_cmp_skills_tooltip.ViewImpl._ViewImpl__createAdvancedTooltipContentWindow (Runtime class dictionary)
- gui.impl.lobby.crew.tooltips.veh_cmp_skills_tooltip.ViewImpl — DECLARES_METHOD → gui.impl.lobby.crew.tooltips.veh_cmp_skills_tooltip.ViewImpl._ViewImpl__createBackportPopOverContent (Runtime class dictionary)
- gui.impl.lobby.crew.tooltips.veh_cmp_skills_tooltip.ViewImpl — DECLARES_METHOD → gui.impl.lobby.crew.tooltips.veh_cmp_skills_tooltip.ViewImpl._ViewImpl__createSpecialTooltipContentWindow (Runtime class dictionary)
- gui.impl.lobby.crew.tooltips.veh_cmp_skills_tooltip.ViewImpl — DECLARES_METHOD → gui.impl.lobby.crew.tooltips.veh_cmp_skills_tooltip.ViewImpl._finalize (Runtime class dictionary)
- gui.impl.lobby.crew.tooltips.veh_cmp_skills_tooltip.ViewImpl — DECLARES_METHOD → gui.impl.lobby.crew.tooltips.veh_cmp_skills_tooltip.ViewImpl._getPopOverLayer (Runtime class dictionary)
- gui.impl.lobby.crew.tooltips.veh_cmp_skills_tooltip.ViewImpl — DECLARES_METHOD → gui.impl.lobby.crew.tooltips.veh_cmp_skills_tooltip.ViewImpl._onLoading (Runtime class dictionary)
- gui.impl.lobby.crew.tooltips.veh_cmp_skills_tooltip.ViewImpl — DECLARES_METHOD → gui.impl.lobby.crew.tooltips.veh_cmp_skills_tooltip.ViewImpl.createContextMenu (Runtime class dictionary)
- gui.impl.lobby.crew.tooltips.veh_cmp_skills_tooltip.ViewImpl — DECLARES_METHOD → gui.impl.lobby.crew.tooltips.veh_cmp_skills_tooltip.ViewImpl.createContextMenuContent (Runtime class dictionary)
- gui.impl.lobby.crew.tooltips.veh_cmp_skills_tooltip.ViewImpl — DECLARES_METHOD → gui.impl.lobby.crew.tooltips.veh_cmp_skills_tooltip.ViewImpl.createPopOver (Runtime class dictionary)
- gui.impl.lobby.crew.tooltips.veh_cmp_skills_tooltip.ViewImpl — DECLARES_METHOD → gui.impl.lobby.crew.tooltips.veh_cmp_skills_tooltip.ViewImpl.createPopOverContent (Runtime class dictionary)
- gui.impl.lobby.crew.tooltips.veh_cmp_skills_tooltip.ViewImpl — DECLARES_METHOD → gui.impl.lobby.crew.tooltips.veh_cmp_skills_tooltip.ViewImpl.createToolTip (Runtime class dictionary)
- gui.impl.lobby.crew.tooltips.veh_cmp_skills_tooltip.ViewImpl — DECLARES_METHOD → gui.impl.lobby.crew.tooltips.veh_cmp_skills_tooltip.ViewImpl.createToolTipContent (Runtime class dictionary)
- gui.impl.lobby.crew.tooltips.veh_cmp_skills_tooltip.ViewImpl — DECLARES_METHOD → gui.impl.lobby.crew.tooltips.veh_cmp_skills_tooltip.ViewImpl.prepareBackportPopOverArgs (Runtime class dictionary)
- gui.impl.lobby.crew.tooltips.veh_cmp_skills_tooltip.ViewImpl — DECLARES_METHOD → gui.impl.lobby.crew.tooltips.veh_cmp_skills_tooltip.ViewImpl.prepareBackportTooltipArgs (Runtime class dictionary)
- gui.impl.lobby.crew.tooltips.veh_cmp_skills_tooltip.ViewImpl — INHERITS → frameworks.wulf.view.view.View (Runtime class __bases__)
- gui.impl.lobby.crew.tooltips.veh_cmp_skills_tooltip.ViewImpl — INHERITS → helpers.events_handler.EventsHandler (Runtime class __bases__)
- gui.impl.lobby.crew.tooltips.veh_cmp_skills_tooltip.ViewImpl — INHERITS → py2to3.patched_typing.Generic (Runtime class __bases__)
- gui.impl.lobby.crew.tooltips.veh_cmp_skills_tooltip.ViewSettings — DECLARES_METHOD → gui.impl.lobby.crew.tooltips.veh_cmp_skills_tooltip.ViewSettings.clear (Runtime class dictionary)
- gui.impl.lobby.crew.tooltips.veh_cmp_skills_tooltip.ViewSettings — DECLARES_PROPERTY → gui.impl.lobby.crew.tooltips.veh_cmp_skills_tooltip.ViewSettings.flags (Runtime property descriptor)
- gui.impl.lobby.crew.tooltips.veh_cmp_skills_tooltip.ViewSettings — DECLARES_PROPERTY → gui.impl.lobby.crew.tooltips.veh_cmp_skills_tooltip.ViewSettings.layoutID (Runtime property descriptor)
- gui.impl.lobby.crew.tooltips.veh_cmp_skills_tooltip.ViewSettings — DECLARES_PROPERTY → gui.impl.lobby.crew.tooltips.veh_cmp_skills_tooltip.ViewSettings.model (Runtime property descriptor)
- gui.impl.lobby.crew.tooltips.veh_cmp_skills_tooltip.ViewSettings — DECLARES_PROPERTY → gui.impl.lobby.crew.tooltips.veh_cmp_skills_tooltip.ViewSettings.proxy (Runtime property descriptor)
- gui.impl.lobby.crew.tooltips.veh_cmp_skills_tooltip.ViewSettings — DECLARES_PROPERTY → gui.impl.lobby.crew.tooltips.veh_cmp_skills_tooltip.ViewSettings.sharedLayoutID (Runtime property descriptor)
- gui.impl.lobby.crew.tooltips.veh_cmp_skills_tooltip.ViewSettings — INHERITS → py2to3.patched_typing.Generic (Runtime class __bases__)
- gui.impl.lobby.crew.tooltips.veh_cmp_skills_tooltip — EXPOSES_RUNTIME_INSTANCE → BWAutoImport.OrderedDict (Instance found in module global namespace)

## Unknowns and follow-up


## Evidence

- 2026-12-12T22:57:15Z | runtime_introspection | Read-only REPL inventory: 39 symbols and 40 relationships.
