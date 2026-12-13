# gui.impl.lobby.crew.free_skill_confirmation_dialog runtime API

- Module: gui.impl.lobby.crew.free_skill_confirmation_dialog
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:23:39Z
- Symbols: 50
- Resources: 0

## Runtime symbols

### gui.impl.lobby.crew.free_skill_confirmation_dialog

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 21, 
  "attribute_names": [
    "BaseCrewDialogTemplateView", 
    "CancelButton", 
    "ConfirmButton", 
    "FreeSkillConfirmationDialog", 
    "IAppLoader", 
    "IItemsCache", 
    "IconSet", 
    "ImageSubstitution", 
    "Placeholder", 
    "R", 
    "SimpleTextContent", 
    "SimpleTextTitle", 
    "backport", 
    "dependency", 
    "typing"
  ]
}

### gui.impl.lobby.crew.free_skill_confirmation_dialog.BaseCrewDialogTemplateView

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "_COMMON_SOUND_SPACE", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_closeClickHandler", 
    "_isClosed"
  ], 
  "bases": [
    "gui.impl.dialogs.dialog_template.DialogTemplateView"
  ]
}

### gui.impl.lobby.crew.free_skill_confirmation_dialog.BaseCrewDialogTemplateView._closeClickHandler

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.free_skill_confirmation_dialog.BaseCrewDialogTemplateView"
}

### gui.impl.lobby.crew.free_skill_confirmation_dialog.CancelButton

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [], 
  "bases": [
    "gui.impl.dialogs.dialog_template_button.ButtonPresenter"
  ]
}

### gui.impl.lobby.crew.free_skill_confirmation_dialog.ConfirmButton

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [], 
  "bases": [
    "gui.impl.dialogs.dialog_template_button.ButtonPresenter"
  ]
}

### gui.impl.lobby.crew.free_skill_confirmation_dialog.FreeSkillConfirmationDialog

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
  "attribute_names": [
    "_FreeSkillConfirmationDialog__appLoader", 
    "_FreeSkillConfirmationDialog__skill", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_itemsCache", 
    "_onLoading"
  ], 
  "bases": [
    "gui.impl.lobby.crew.dialogs.base_crew_dialog_template_view.BaseCrewDialogTemplateView"
  ]
}

### gui.impl.lobby.crew.free_skill_confirmation_dialog.FreeSkillConfirmationDialog._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.free_skill_confirmation_dialog.FreeSkillConfirmationDialog"
}

### gui.impl.lobby.crew.free_skill_confirmation_dialog.IAppLoader

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 27, 
  "attribute_names": [
    "attachCursor", 
    "changeSpace", 
    "createBattle", 
    "createLobby", 
    "destroyBattle", 
    "destroyLobby", 
    "detachCursor", 
    "fini", 
    "getApp", 
    "getAppStateID", 
    "getDefBattleApp", 
    "getDefLobbyApp", 
    "getSpaceID", 
    "getWaitingWorker", 
    "handleKey", 
    "init", 
    "onGUIInitialized", 
    "onGUISpaceBeforeEnter", 
    "onGUISpaceEntered", 
    "onGUISpaceLeft", 
    "showLobby", 
    "switchAccountEntity", 
    "syncCursor"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.impl.lobby.crew.free_skill_confirmation_dialog.IAppLoader.attachCursor

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.free_skill_confirmation_dialog.IAppLoader"
}

### gui.impl.lobby.crew.free_skill_confirmation_dialog.IAppLoader.changeSpace

- Kind: method
- Signature: (self, space)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.free_skill_confirmation_dialog.IAppLoader"
}

### gui.impl.lobby.crew.free_skill_confirmation_dialog.IAppLoader.createBattle

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.free_skill_confirmation_dialog.IAppLoader"
}

### gui.impl.lobby.crew.free_skill_confirmation_dialog.IAppLoader.createLobby

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.free_skill_confirmation_dialog.IAppLoader"
}

### gui.impl.lobby.crew.free_skill_confirmation_dialog.IAppLoader.destroyBattle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.free_skill_confirmation_dialog.IAppLoader"
}

### gui.impl.lobby.crew.free_skill_confirmation_dialog.IAppLoader.destroyLobby

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.free_skill_confirmation_dialog.IAppLoader"
}

### gui.impl.lobby.crew.free_skill_confirmation_dialog.IAppLoader.detachCursor

- Kind: method
- Signature: (self, appNS)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.free_skill_confirmation_dialog.IAppLoader"
}

### gui.impl.lobby.crew.free_skill_confirmation_dialog.IAppLoader.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.free_skill_confirmation_dialog.IAppLoader"
}

### gui.impl.lobby.crew.free_skill_confirmation_dialog.IAppLoader.getApp

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.free_skill_confirmation_dialog.IAppLoader"
}

### gui.impl.lobby.crew.free_skill_confirmation_dialog.IAppLoader.getAppStateID

- Kind: method
- Signature: (self, appNS)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.free_skill_confirmation_dialog.IAppLoader"
}

### gui.impl.lobby.crew.free_skill_confirmation_dialog.IAppLoader.getDefBattleApp

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.free_skill_confirmation_dialog.IAppLoader"
}

### gui.impl.lobby.crew.free_skill_confirmation_dialog.IAppLoader.getDefLobbyApp

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.free_skill_confirmation_dialog.IAppLoader"
}

### gui.impl.lobby.crew.free_skill_confirmation_dialog.IAppLoader.getSpaceID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.free_skill_confirmation_dialog.IAppLoader"
}

### gui.impl.lobby.crew.free_skill_confirmation_dialog.IAppLoader.getWaitingWorker

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.free_skill_confirmation_dialog.IAppLoader"
}

### gui.impl.lobby.crew.free_skill_confirmation_dialog.IAppLoader.handleKey

- Kind: method
- Signature: (self, appNS, isDown, key, mods)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.free_skill_confirmation_dialog.IAppLoader"
}

### gui.impl.lobby.crew.free_skill_confirmation_dialog.IAppLoader.init

- Kind: method
- Signature: (self, appFactory)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.free_skill_confirmation_dialog.IAppLoader"
}

### gui.impl.lobby.crew.free_skill_confirmation_dialog.IAppLoader.showLobby

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.free_skill_confirmation_dialog.IAppLoader"
}

### gui.impl.lobby.crew.free_skill_confirmation_dialog.IAppLoader.switchAccountEntity

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.free_skill_confirmation_dialog.IAppLoader"
}

### gui.impl.lobby.crew.free_skill_confirmation_dialog.IAppLoader.syncCursor

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.free_skill_confirmation_dialog.IAppLoader"
}

### gui.impl.lobby.crew.free_skill_confirmation_dialog.IItemsCache

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "compatVehiclesCache", 
    "fini", 
    "init", 
    "items", 
    "onDisconnected", 
    "onPMSyncCompleted", 
    "onSyncCompleted", 
    "onSyncStarted", 
    "update", 
    "waitForSync"
  ], 
  "bases": [
    "skeletons.gui.shared.utils.requesters.IRequester"
  ]
}

### gui.impl.lobby.crew.free_skill_confirmation_dialog.IItemsCache.compatVehiclesCache

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.free_skill_confirmation_dialog.IItemsCache"
}

### gui.impl.lobby.crew.free_skill_confirmation_dialog.IItemsCache.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.free_skill_confirmation_dialog.IItemsCache"
}

### gui.impl.lobby.crew.free_skill_confirmation_dialog.IItemsCache.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.free_skill_confirmation_dialog.IItemsCache"
}

### gui.impl.lobby.crew.free_skill_confirmation_dialog.IItemsCache.items

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.free_skill_confirmation_dialog.IItemsCache"
}

### gui.impl.lobby.crew.free_skill_confirmation_dialog.IItemsCache.onDisconnected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.free_skill_confirmation_dialog.IItemsCache"
}

### gui.impl.lobby.crew.free_skill_confirmation_dialog.IItemsCache.update

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.free_skill_confirmation_dialog.IItemsCache"
}

### gui.impl.lobby.crew.free_skill_confirmation_dialog.IItemsCache.waitForSync

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.free_skill_confirmation_dialog.IItemsCache"
}

### gui.impl.lobby.crew.free_skill_confirmation_dialog.IconSet

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_itemsCache"
  ], 
  "bases": [
    "gui.impl.dialogs.sub_views.icon.multiple_icons_set.MultipleIconsSet"
  ]
}

### gui.impl.lobby.crew.free_skill_confirmation_dialog.ImageSubstitution

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

ImageSubstitution(resourceID, placeholder, marginTop, marginRight, marginBottom, marginLeft)

Attributes JSON:
{
  "attribute_count": 18, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "marginBottom", 
    "marginLeft", 
    "marginRight", 
    "marginTop", 
    "placeholder", 
    "resourceID"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

### gui.impl.lobby.crew.free_skill_confirmation_dialog.ImageSubstitution._asdict

- Kind: method
- Signature: (t)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.free_skill_confirmation_dialog.ImageSubstitution"
}

### gui.impl.lobby.crew.free_skill_confirmation_dialog.ImageSubstitution._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new ImageSubstitution object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.free_skill_confirmation_dialog.ImageSubstitution"
}

### gui.impl.lobby.crew.free_skill_confirmation_dialog.ImageSubstitution._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new ImageSubstitution object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.free_skill_confirmation_dialog.ImageSubstitution"
}

### gui.impl.lobby.crew.free_skill_confirmation_dialog.ImageSubstitution.marginBottom

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 4

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.free_skill_confirmation_dialog.ImageSubstitution"
}

### gui.impl.lobby.crew.free_skill_confirmation_dialog.ImageSubstitution.marginLeft

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 5

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.free_skill_confirmation_dialog.ImageSubstitution"
}

### gui.impl.lobby.crew.free_skill_confirmation_dialog.ImageSubstitution.marginRight

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 3

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.free_skill_confirmation_dialog.ImageSubstitution"
}

### gui.impl.lobby.crew.free_skill_confirmation_dialog.ImageSubstitution.marginTop

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 2

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.free_skill_confirmation_dialog.ImageSubstitution"
}

### gui.impl.lobby.crew.free_skill_confirmation_dialog.ImageSubstitution.placeholder

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 1

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.free_skill_confirmation_dialog.ImageSubstitution"
}

### gui.impl.lobby.crew.free_skill_confirmation_dialog.ImageSubstitution.resourceID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 0

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.free_skill_confirmation_dialog.ImageSubstitution"
}

### gui.impl.lobby.crew.free_skill_confirmation_dialog.Placeholder

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "CONTENT", 
    "FOOTER", 
    "ICON", 
    "TITLE", 
    "TOP_RIGHT", 
    "_initialize"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

### gui.impl.lobby.crew.free_skill_confirmation_dialog.Placeholder._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.free_skill_confirmation_dialog.Placeholder"
}

### gui.impl.lobby.crew.free_skill_confirmation_dialog.SimpleTextContent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "_LAYOUT_DYN_ACCESSOR", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry"
  ], 
  "bases": [
    "gui.impl.dialogs.sub_views.common.simple_text.SimpleText"
  ]
}

### gui.impl.lobby.crew.free_skill_confirmation_dialog.SimpleTextTitle

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "_LAYOUT_DYN_ACCESSOR", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry"
  ], 
  "bases": [
    "gui.impl.dialogs.sub_views.common.simple_text.SimpleText"
  ]
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- gui.impl.lobby.crew.free_skill_confirmation_dialog.BaseCrewDialogTemplateView — DECLARES_METHOD → gui.impl.lobby.crew.free_skill_confirmation_dialog.BaseCrewDialogTemplateView._closeClickHandler (Runtime class dictionary)
- gui.impl.lobby.crew.free_skill_confirmation_dialog.BaseCrewDialogTemplateView — INHERITS → gui.impl.dialogs.dialog_template.DialogTemplateView (Runtime class __bases__)
- gui.impl.lobby.crew.free_skill_confirmation_dialog.CancelButton — INHERITS → gui.impl.dialogs.dialog_template_button.ButtonPresenter (Runtime class __bases__)
- gui.impl.lobby.crew.free_skill_confirmation_dialog.ConfirmButton — INHERITS → gui.impl.dialogs.dialog_template_button.ButtonPresenter (Runtime class __bases__)
- gui.impl.lobby.crew.free_skill_confirmation_dialog.FreeSkillConfirmationDialog — DECLARES_METHOD → gui.impl.lobby.crew.free_skill_confirmation_dialog.FreeSkillConfirmationDialog._onLoading (Runtime class dictionary)
- gui.impl.lobby.crew.free_skill_confirmation_dialog.FreeSkillConfirmationDialog — INHERITS → gui.impl.lobby.crew.dialogs.base_crew_dialog_template_view.BaseCrewDialogTemplateView (Runtime class __bases__)
- gui.impl.lobby.crew.free_skill_confirmation_dialog.IAppLoader — DECLARES_METHOD → gui.impl.lobby.crew.free_skill_confirmation_dialog.IAppLoader.attachCursor (Runtime class dictionary)
- gui.impl.lobby.crew.free_skill_confirmation_dialog.IAppLoader — DECLARES_METHOD → gui.impl.lobby.crew.free_skill_confirmation_dialog.IAppLoader.changeSpace (Runtime class dictionary)
- gui.impl.lobby.crew.free_skill_confirmation_dialog.IAppLoader — DECLARES_METHOD → gui.impl.lobby.crew.free_skill_confirmation_dialog.IAppLoader.createBattle (Runtime class dictionary)
- gui.impl.lobby.crew.free_skill_confirmation_dialog.IAppLoader — DECLARES_METHOD → gui.impl.lobby.crew.free_skill_confirmation_dialog.IAppLoader.createLobby (Runtime class dictionary)
- gui.impl.lobby.crew.free_skill_confirmation_dialog.IAppLoader — DECLARES_METHOD → gui.impl.lobby.crew.free_skill_confirmation_dialog.IAppLoader.destroyBattle (Runtime class dictionary)
- gui.impl.lobby.crew.free_skill_confirmation_dialog.IAppLoader — DECLARES_METHOD → gui.impl.lobby.crew.free_skill_confirmation_dialog.IAppLoader.destroyLobby (Runtime class dictionary)
- gui.impl.lobby.crew.free_skill_confirmation_dialog.IAppLoader — DECLARES_METHOD → gui.impl.lobby.crew.free_skill_confirmation_dialog.IAppLoader.detachCursor (Runtime class dictionary)
- gui.impl.lobby.crew.free_skill_confirmation_dialog.IAppLoader — DECLARES_METHOD → gui.impl.lobby.crew.free_skill_confirmation_dialog.IAppLoader.fini (Runtime class dictionary)
- gui.impl.lobby.crew.free_skill_confirmation_dialog.IAppLoader — DECLARES_METHOD → gui.impl.lobby.crew.free_skill_confirmation_dialog.IAppLoader.getApp (Runtime class dictionary)
- gui.impl.lobby.crew.free_skill_confirmation_dialog.IAppLoader — DECLARES_METHOD → gui.impl.lobby.crew.free_skill_confirmation_dialog.IAppLoader.getAppStateID (Runtime class dictionary)
- gui.impl.lobby.crew.free_skill_confirmation_dialog.IAppLoader — DECLARES_METHOD → gui.impl.lobby.crew.free_skill_confirmation_dialog.IAppLoader.getDefBattleApp (Runtime class dictionary)
- gui.impl.lobby.crew.free_skill_confirmation_dialog.IAppLoader — DECLARES_METHOD → gui.impl.lobby.crew.free_skill_confirmation_dialog.IAppLoader.getDefLobbyApp (Runtime class dictionary)
- gui.impl.lobby.crew.free_skill_confirmation_dialog.IAppLoader — DECLARES_METHOD → gui.impl.lobby.crew.free_skill_confirmation_dialog.IAppLoader.getSpaceID (Runtime class dictionary)
- gui.impl.lobby.crew.free_skill_confirmation_dialog.IAppLoader — DECLARES_METHOD → gui.impl.lobby.crew.free_skill_confirmation_dialog.IAppLoader.getWaitingWorker (Runtime class dictionary)
- gui.impl.lobby.crew.free_skill_confirmation_dialog.IAppLoader — DECLARES_METHOD → gui.impl.lobby.crew.free_skill_confirmation_dialog.IAppLoader.handleKey (Runtime class dictionary)
- gui.impl.lobby.crew.free_skill_confirmation_dialog.IAppLoader — DECLARES_METHOD → gui.impl.lobby.crew.free_skill_confirmation_dialog.IAppLoader.init (Runtime class dictionary)
- gui.impl.lobby.crew.free_skill_confirmation_dialog.IAppLoader — DECLARES_METHOD → gui.impl.lobby.crew.free_skill_confirmation_dialog.IAppLoader.showLobby (Runtime class dictionary)
- gui.impl.lobby.crew.free_skill_confirmation_dialog.IAppLoader — DECLARES_METHOD → gui.impl.lobby.crew.free_skill_confirmation_dialog.IAppLoader.switchAccountEntity (Runtime class dictionary)
- gui.impl.lobby.crew.free_skill_confirmation_dialog.IAppLoader — DECLARES_METHOD → gui.impl.lobby.crew.free_skill_confirmation_dialog.IAppLoader.syncCursor (Runtime class dictionary)
- gui.impl.lobby.crew.free_skill_confirmation_dialog.IAppLoader — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.crew.free_skill_confirmation_dialog.IItemsCache — DECLARES_METHOD → gui.impl.lobby.crew.free_skill_confirmation_dialog.IItemsCache.fini (Runtime class dictionary)
- gui.impl.lobby.crew.free_skill_confirmation_dialog.IItemsCache — DECLARES_METHOD → gui.impl.lobby.crew.free_skill_confirmation_dialog.IItemsCache.init (Runtime class dictionary)
- gui.impl.lobby.crew.free_skill_confirmation_dialog.IItemsCache — DECLARES_METHOD → gui.impl.lobby.crew.free_skill_confirmation_dialog.IItemsCache.onDisconnected (Runtime class dictionary)
- gui.impl.lobby.crew.free_skill_confirmation_dialog.IItemsCache — DECLARES_METHOD → gui.impl.lobby.crew.free_skill_confirmation_dialog.IItemsCache.update (Runtime class dictionary)
- gui.impl.lobby.crew.free_skill_confirmation_dialog.IItemsCache — DECLARES_PROPERTY → gui.impl.lobby.crew.free_skill_confirmation_dialog.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- gui.impl.lobby.crew.free_skill_confirmation_dialog.IItemsCache — DECLARES_PROPERTY → gui.impl.lobby.crew.free_skill_confirmation_dialog.IItemsCache.items (Runtime property descriptor)
- gui.impl.lobby.crew.free_skill_confirmation_dialog.IItemsCache — DECLARES_PROPERTY → gui.impl.lobby.crew.free_skill_confirmation_dialog.IItemsCache.waitForSync (Runtime property descriptor)
- gui.impl.lobby.crew.free_skill_confirmation_dialog.IItemsCache — INHERITS → skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- gui.impl.lobby.crew.free_skill_confirmation_dialog.IconSet — INHERITS → gui.impl.dialogs.sub_views.icon.multiple_icons_set.MultipleIconsSet (Runtime class __bases__)
- gui.impl.lobby.crew.free_skill_confirmation_dialog.ImageSubstitution — DECLARES_METHOD → gui.impl.lobby.crew.free_skill_confirmation_dialog.ImageSubstitution._asdict (Runtime class dictionary)
- gui.impl.lobby.crew.free_skill_confirmation_dialog.ImageSubstitution — DECLARES_METHOD → gui.impl.lobby.crew.free_skill_confirmation_dialog.ImageSubstitution._make (Runtime class dictionary)
- gui.impl.lobby.crew.free_skill_confirmation_dialog.ImageSubstitution — DECLARES_METHOD → gui.impl.lobby.crew.free_skill_confirmation_dialog.ImageSubstitution._replace (Runtime class dictionary)
- gui.impl.lobby.crew.free_skill_confirmation_dialog.ImageSubstitution — DECLARES_PROPERTY → gui.impl.lobby.crew.free_skill_confirmation_dialog.ImageSubstitution.marginBottom (Runtime property descriptor)
- gui.impl.lobby.crew.free_skill_confirmation_dialog.ImageSubstitution — DECLARES_PROPERTY → gui.impl.lobby.crew.free_skill_confirmation_dialog.ImageSubstitution.marginLeft (Runtime property descriptor)
- gui.impl.lobby.crew.free_skill_confirmation_dialog.ImageSubstitution — DECLARES_PROPERTY → gui.impl.lobby.crew.free_skill_confirmation_dialog.ImageSubstitution.marginRight (Runtime property descriptor)
- gui.impl.lobby.crew.free_skill_confirmation_dialog.ImageSubstitution — DECLARES_PROPERTY → gui.impl.lobby.crew.free_skill_confirmation_dialog.ImageSubstitution.marginTop (Runtime property descriptor)
- gui.impl.lobby.crew.free_skill_confirmation_dialog.ImageSubstitution — DECLARES_PROPERTY → gui.impl.lobby.crew.free_skill_confirmation_dialog.ImageSubstitution.placeholder (Runtime property descriptor)
- gui.impl.lobby.crew.free_skill_confirmation_dialog.ImageSubstitution — DECLARES_PROPERTY → gui.impl.lobby.crew.free_skill_confirmation_dialog.ImageSubstitution.resourceID (Runtime property descriptor)
- gui.impl.lobby.crew.free_skill_confirmation_dialog.ImageSubstitution — INHERITS → __builtin__.tuple (Runtime class __bases__)
- gui.impl.lobby.crew.free_skill_confirmation_dialog.Placeholder — DECLARES_METHOD → gui.impl.lobby.crew.free_skill_confirmation_dialog.Placeholder._initialize (Runtime class dictionary)
- gui.impl.lobby.crew.free_skill_confirmation_dialog.Placeholder — INHERITS → frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.lobby.crew.free_skill_confirmation_dialog.SimpleTextContent — INHERITS → gui.impl.dialogs.sub_views.common.simple_text.SimpleText (Runtime class __bases__)
- gui.impl.lobby.crew.free_skill_confirmation_dialog.SimpleTextTitle — INHERITS → gui.impl.dialogs.sub_views.common.simple_text.SimpleText (Runtime class __bases__)
- gui.impl.lobby.crew.free_skill_confirmation_dialog — IMPORTS → gui.impl.backport (Runtime module namespace reference)
- gui.impl.lobby.crew.free_skill_confirmation_dialog — IMPORTS → helpers.dependency (Runtime module namespace reference)
- gui.impl.lobby.crew.free_skill_confirmation_dialog — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-12T22:56:47Z | runtime_introspection | Read-only REPL inventory: 50 symbols and 52 relationships.
