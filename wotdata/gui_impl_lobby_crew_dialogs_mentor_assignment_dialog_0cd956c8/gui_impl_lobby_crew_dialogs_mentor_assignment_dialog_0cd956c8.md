# gui.impl.lobby.crew.dialogs.mentor_assignment_dialog runtime API

- Module: gui.impl.lobby.crew.dialogs.mentor_assignment_dialog
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:19:54Z
- Symbols: 103
- Resources: 0

## Runtime symbols

### gui.impl.lobby.crew.dialogs.mentor_assignment_dialog

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 24, 
  "attribute_names": [
    "BaseCrewDialogTemplateView", 
    "CancelButton", 
    "ConfirmButton", 
    "DialogButtons", 
    "DisplayFlags", 
    "EmptySkillTooltip", 
    "IAppLoader", 
    "IGuiItemsFactory", 
    "IItemsCache", 
    "MentorAssignmentDialog", 
    "MentorAssignmentDialogModel", 
    "NAMES", 
    "R", 
    "SOUNDS", 
    "SoundGroups", 
    "TOOLTIPS_CONSTANTS", 
    "TooltipConstants", 
    "_packTankman", 
    "crewMemberRealSkillLevel", 
    "dependency", 
    "getTankmanIndex", 
    "packBaseTankman", 
    "setTmanMajorSkillsModel", 
    "typing"
  ]
}

### gui.impl.lobby.crew.dialogs.mentor_assignment_dialog.BaseCrewDialogTemplateView

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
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

### gui.impl.lobby.crew.dialogs.mentor_assignment_dialog.BaseCrewDialogTemplateView._closeClickHandler

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.dialogs.mentor_assignment_dialog.BaseCrewDialogTemplateView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "args"
    ], 
    "code_flags": 67, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/impl/lobby/crew/dialogs/base_crew_dialog_template_view.py", 
    "first_line": 14, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.dialogs.mentor_assignment_dialog.CancelButton

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "gui.impl.dialogs.dialog_template_button.ButtonPresenter"
  ]
}

### gui.impl.lobby.crew.dialogs.mentor_assignment_dialog.ConfirmButton

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "gui.impl.dialogs.dialog_template_button.ButtonPresenter"
  ]
}

### gui.impl.lobby.crew.dialogs.mentor_assignment_dialog.DialogButtons

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "ACCEPT_BUTTONS", 
    "ALL", 
    "CANCEL", 
    "PURCHASE", 
    "RESEARCH", 
    "SUBMIT"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### gui.impl.lobby.crew.dialogs.mentor_assignment_dialog.DisplayFlags

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "DISABLERESPONSIVECONTENTPOSITION", 
    "RESPONSIVECLOSEPOSITION", 
    "RESPONSIVEHEADER", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### gui.impl.lobby.crew.dialogs.mentor_assignment_dialog.EmptySkillTooltip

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
    "_onLoading", 
    "_skillIndex", 
    "_tankman", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_impl.ViewImpl"
  ]
}

### gui.impl.lobby.crew.dialogs.mentor_assignment_dialog.EmptySkillTooltip._onLoading

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.dialogs.mentor_assignment_dialog.EmptySkillTooltip", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/tooltips/empty_skill_tooltip.py", 
    "first_line": 28, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.dialogs.mentor_assignment_dialog.EmptySkillTooltip.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.dialogs.mentor_assignment_dialog.EmptySkillTooltip"
}

### gui.impl.lobby.crew.dialogs.mentor_assignment_dialog.IAppLoader

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 23, 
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

### gui.impl.lobby.crew.dialogs.mentor_assignment_dialog.IAppLoader.attachCursor

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.dialogs.mentor_assignment_dialog.IAppLoader", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "appNS", 
      "flags"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "0"
    ], 
    "filename": "scripts/client/skeletons/gui/app_loader.py", 
    "first_line": 383, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.dialogs.mentor_assignment_dialog.IAppLoader.changeSpace

- Kind: method
- Signature: (self, space)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.dialogs.mentor_assignment_dialog.IAppLoader", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "space"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/app_loader.py", 
    "first_line": 348, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.dialogs.mentor_assignment_dialog.IAppLoader.createBattle

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.dialogs.mentor_assignment_dialog.IAppLoader", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "arenaGuiType"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "0"
    ], 
    "filename": "scripts/client/skeletons/gui/app_loader.py", 
    "first_line": 373, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.dialogs.mentor_assignment_dialog.IAppLoader.createLobby

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.dialogs.mentor_assignment_dialog.IAppLoader", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/app_loader.py", 
    "first_line": 353, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.dialogs.mentor_assignment_dialog.IAppLoader.destroyBattle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.dialogs.mentor_assignment_dialog.IAppLoader", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/app_loader.py", 
    "first_line": 378, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.dialogs.mentor_assignment_dialog.IAppLoader.destroyLobby

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.dialogs.mentor_assignment_dialog.IAppLoader", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/app_loader.py", 
    "first_line": 358, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.dialogs.mentor_assignment_dialog.IAppLoader.detachCursor

- Kind: method
- Signature: (self, appNS)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.dialogs.mentor_assignment_dialog.IAppLoader", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "appNS"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/app_loader.py", 
    "first_line": 388, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.dialogs.mentor_assignment_dialog.IAppLoader.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.dialogs.mentor_assignment_dialog.IAppLoader", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/app_loader.py", 
    "first_line": 298, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.dialogs.mentor_assignment_dialog.IAppLoader.getApp

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.dialogs.mentor_assignment_dialog.IAppLoader", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "appNS"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/app_loader.py", 
    "first_line": 320, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.dialogs.mentor_assignment_dialog.IAppLoader.getAppStateID

- Kind: method
- Signature: (self, appNS)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.dialogs.mentor_assignment_dialog.IAppLoader", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "appNS"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/app_loader.py", 
    "first_line": 312, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.dialogs.mentor_assignment_dialog.IAppLoader.getDefBattleApp

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.dialogs.mentor_assignment_dialog.IAppLoader", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/app_loader.py", 
    "first_line": 336, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.dialogs.mentor_assignment_dialog.IAppLoader.getDefLobbyApp

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.dialogs.mentor_assignment_dialog.IAppLoader", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/app_loader.py", 
    "first_line": 329, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.dialogs.mentor_assignment_dialog.IAppLoader.getSpaceID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.dialogs.mentor_assignment_dialog.IAppLoader", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/app_loader.py", 
    "first_line": 305, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.dialogs.mentor_assignment_dialog.IAppLoader.getWaitingWorker

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.dialogs.mentor_assignment_dialog.IAppLoader", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/app_loader.py", 
    "first_line": 343, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.dialogs.mentor_assignment_dialog.IAppLoader.handleKey

- Kind: method
- Signature: (self, appNS, isDown, key, mods)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.dialogs.mentor_assignment_dialog.IAppLoader", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "appNS", 
      "isDown", 
      "key", 
      "mods"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/app_loader.py", 
    "first_line": 398, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.dialogs.mentor_assignment_dialog.IAppLoader.init

- Kind: method
- Signature: (self, appFactory)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.dialogs.mentor_assignment_dialog.IAppLoader", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "appFactory"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/app_loader.py", 
    "first_line": 290, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.dialogs.mentor_assignment_dialog.IAppLoader.showLobby

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.dialogs.mentor_assignment_dialog.IAppLoader", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/app_loader.py", 
    "first_line": 363, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.dialogs.mentor_assignment_dialog.IAppLoader.switchAccountEntity

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.dialogs.mentor_assignment_dialog.IAppLoader", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/app_loader.py", 
    "first_line": 368, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.dialogs.mentor_assignment_dialog.IAppLoader.syncCursor

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.dialogs.mentor_assignment_dialog.IAppLoader", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "appNS", 
      "flags"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "0"
    ], 
    "filename": "scripts/client/skeletons/gui/app_loader.py", 
    "first_line": 393, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.dialogs.mentor_assignment_dialog.IGuiItemsFactory

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 25, 
  "attribute_names": [
    "clear", 
    "createAccountDossier", 
    "createBadge", 
    "createCustomization", 
    "createEquipment", 
    "createGuiItem", 
    "createGuiItemFromCompactDescr", 
    "createGuiItemsOfSameType", 
    "createLootBox", 
    "createModuleMechanicItem", 
    "createOptionalDevice", 
    "createOutfit", 
    "createShell", 
    "createTankman", 
    "createTankmanDossier", 
    "createVehPostProgression", 
    "createVehicle", 
    "createVehicleChassis", 
    "createVehicleDossier", 
    "createVehicleEngine", 
    "createVehicleFuelTank", 
    "createVehicleGun", 
    "createVehicleMechanicItem", 
    "createVehicleRadio", 
    "createVehicleTurret"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.impl.lobby.crew.dialogs.mentor_assignment_dialog.IGuiItemsFactory.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.dialogs.mentor_assignment_dialog.IGuiItemsFactory", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/gui_items.py", 
    "first_line": 23, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.dialogs.mentor_assignment_dialog.IGuiItemsFactory.createAccountDossier

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.dialogs.mentor_assignment_dialog.IGuiItemsFactory", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "dossier", 
      "playerDBID", 
      "rated7x7Seasons"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/shared/gui_items.py", 
    "first_line": 77, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.dialogs.mentor_assignment_dialog.IGuiItemsFactory.createBadge

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.dialogs.mentor_assignment_dialog.IGuiItemsFactory", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "descriptor", 
      "proxy", 
      "extraData", 
      "receivedBadges"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      "", 
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/shared/gui_items.py", 
    "first_line": 84, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.dialogs.mentor_assignment_dialog.IGuiItemsFactory.createCustomization

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.dialogs.mentor_assignment_dialog.IGuiItemsFactory", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "intCompactDescr", 
      "proxy"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/shared/gui_items.py", 
    "first_line": 90, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.dialogs.mentor_assignment_dialog.IGuiItemsFactory.createEquipment

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.dialogs.mentor_assignment_dialog.IGuiItemsFactory", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "intCompactDescr", 
      "proxy", 
      "isBoughtForCredits"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      "False"
    ], 
    "filename": "scripts/client/skeletons/gui/shared/gui_items.py", 
    "first_line": 38, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.dialogs.mentor_assignment_dialog.IGuiItemsFactory.createGuiItem

- Kind: method
- Signature: (self, itemTypeIdx, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.dialogs.mentor_assignment_dialog.IGuiItemsFactory", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "itemTypeIdx"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/gui_items.py", 
    "first_line": 29, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.impl.lobby.crew.dialogs.mentor_assignment_dialog.IGuiItemsFactory.createGuiItemFromCompactDescr

- Kind: method
- Signature: (self, compactDescr, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.dialogs.mentor_assignment_dialog.IGuiItemsFactory", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "compactDescr"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/gui_items.py", 
    "first_line": 32, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.impl.lobby.crew.dialogs.mentor_assignment_dialog.IGuiItemsFactory.createGuiItemsOfSameType

- Kind: method
- Signature: (self, itemTypeIdx, compactDecrs, proxy, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.dialogs.mentor_assignment_dialog.IGuiItemsFactory", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "itemTypeIdx", 
      "compactDecrs", 
      "proxy"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/gui_items.py", 
    "first_line": 26, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.impl.lobby.crew.dialogs.mentor_assignment_dialog.IGuiItemsFactory.createLootBox

- Kind: method
- Signature: (self, lootBoxID, lootBoxConfig, count)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.dialogs.mentor_assignment_dialog.IGuiItemsFactory", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "lootBoxID", 
      "lootBoxConfig", 
      "count"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/gui_items.py", 
    "first_line": 87, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.dialogs.mentor_assignment_dialog.IGuiItemsFactory.createModuleMechanicItem

- Kind: method
- Signature: (self, mechanic, itemType, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.dialogs.mentor_assignment_dialog.IGuiItemsFactory", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "mechanic", 
      "itemType"
    ], 
    "code_flags": 16459, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/gui_items.py", 
    "first_line": 100, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

### gui.impl.lobby.crew.dialogs.mentor_assignment_dialog.IGuiItemsFactory.createOptionalDevice

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.dialogs.mentor_assignment_dialog.IGuiItemsFactory", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "intCompactDescr", 
      "proxy"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/shared/gui_items.py", 
    "first_line": 41, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.dialogs.mentor_assignment_dialog.IGuiItemsFactory.createOutfit

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.dialogs.mentor_assignment_dialog.IGuiItemsFactory", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "strCompactDescr", 
      "component", 
      "vehicleCD"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      "", 
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/shared/gui_items.py", 
    "first_line": 93, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.dialogs.mentor_assignment_dialog.IGuiItemsFactory.createShell

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.dialogs.mentor_assignment_dialog.IGuiItemsFactory", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "intCompactDescr", 
      "count", 
      "proxy", 
      "isBoughtForCredits"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "0", 
      "", 
      "False"
    ], 
    "filename": "scripts/client/skeletons/gui/shared/gui_items.py", 
    "first_line": 35, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.dialogs.mentor_assignment_dialog.IGuiItemsFactory.createTankman

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.dialogs.mentor_assignment_dialog.IGuiItemsFactory", 
  "signature_details": {
    "arg_count": 8, 
    "argument_names": [
      "self", 
      "strCompactDescr", 
      "inventoryID", 
      "vehicle", 
      "dismissedAt", 
      "proxy", 
      "vehicleSlotIdx", 
      "bonusSkillsLevels"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "-1", 
      "", 
      "", 
      "", 
      "-1", 
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/shared/gui_items.py", 
    "first_line": 67, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.dialogs.mentor_assignment_dialog.IGuiItemsFactory.createTankmanDossier

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.dialogs.mentor_assignment_dialog.IGuiItemsFactory", 
  "signature_details": {
    "arg_count": 6, 
    "argument_names": [
      "self", 
      "tmanDescr", 
      "tankmanDossierDescr", 
      "extDossier", 
      "playerDBID", 
      "currentVehicleItem"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/shared/gui_items.py", 
    "first_line": 72, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.dialogs.mentor_assignment_dialog.IGuiItemsFactory.createVehPostProgression

- Kind: method
- Signature: (self, vehIntCD, state, vehType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.dialogs.mentor_assignment_dialog.IGuiItemsFactory", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "vehIntCD", 
      "state", 
      "vehType"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/gui_items.py", 
    "first_line": 96, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.dialogs.mentor_assignment_dialog.IGuiItemsFactory.createVehicle

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.dialogs.mentor_assignment_dialog.IGuiItemsFactory", 
  "signature_details": {
    "arg_count": 7, 
    "argument_names": [
      "self", 
      "strCompactDescr", 
      "inventoryID", 
      "typeCompDescr", 
      "proxy", 
      "extData", 
      "invData"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      "-1", 
      "", 
      "", 
      "", 
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/shared/gui_items.py", 
    "first_line": 63, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.dialogs.mentor_assignment_dialog.IGuiItemsFactory.createVehicleChassis

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.dialogs.mentor_assignment_dialog.IGuiItemsFactory", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "intCompactDescr", 
      "proxy", 
      "descriptor"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/shared/gui_items.py", 
    "first_line": 48, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.dialogs.mentor_assignment_dialog.IGuiItemsFactory.createVehicleDossier

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.dialogs.mentor_assignment_dialog.IGuiItemsFactory", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "dossier", 
      "vehTypeCompDescr", 
      "playerDBID"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/shared/gui_items.py", 
    "first_line": 81, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.dialogs.mentor_assignment_dialog.IGuiItemsFactory.createVehicleEngine

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.dialogs.mentor_assignment_dialog.IGuiItemsFactory", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "intCompactDescr", 
      "proxy", 
      "descriptor"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/shared/gui_items.py", 
    "first_line": 54, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.dialogs.mentor_assignment_dialog.IGuiItemsFactory.createVehicleFuelTank

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.dialogs.mentor_assignment_dialog.IGuiItemsFactory", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "intCompactDescr", 
      "proxy", 
      "descriptor"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/shared/gui_items.py", 
    "first_line": 60, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.dialogs.mentor_assignment_dialog.IGuiItemsFactory.createVehicleGun

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.dialogs.mentor_assignment_dialog.IGuiItemsFactory", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "intCompactDescr", 
      "proxy", 
      "descriptor"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/shared/gui_items.py", 
    "first_line": 44, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.dialogs.mentor_assignment_dialog.IGuiItemsFactory.createVehicleMechanicItem

- Kind: method
- Signature: (self, mechanic, vehIntCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.dialogs.mentor_assignment_dialog.IGuiItemsFactory", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "mechanic", 
      "vehIntCD"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/gui_items.py", 
    "first_line": 104, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.dialogs.mentor_assignment_dialog.IGuiItemsFactory.createVehicleRadio

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.dialogs.mentor_assignment_dialog.IGuiItemsFactory", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "intCompactDescr", 
      "proxy", 
      "descriptor"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/shared/gui_items.py", 
    "first_line": 57, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.dialogs.mentor_assignment_dialog.IGuiItemsFactory.createVehicleTurret

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.dialogs.mentor_assignment_dialog.IGuiItemsFactory", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "intCompactDescr", 
      "proxy", 
      "descriptor"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/shared/gui_items.py", 
    "first_line": 51, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.dialogs.mentor_assignment_dialog.IItemsCache

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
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

### gui.impl.lobby.crew.dialogs.mentor_assignment_dialog.IItemsCache.compatVehiclesCache

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.dialogs.mentor_assignment_dialog.IItemsCache"
}

### gui.impl.lobby.crew.dialogs.mentor_assignment_dialog.IItemsCache.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.dialogs.mentor_assignment_dialog.IItemsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/__init__.py", 
    "first_line": 30, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.dialogs.mentor_assignment_dialog.IItemsCache.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.dialogs.mentor_assignment_dialog.IItemsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/__init__.py", 
    "first_line": 27, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.dialogs.mentor_assignment_dialog.IItemsCache.items

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.dialogs.mentor_assignment_dialog.IItemsCache"
}

### gui.impl.lobby.crew.dialogs.mentor_assignment_dialog.IItemsCache.onDisconnected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.dialogs.mentor_assignment_dialog.IItemsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/__init__.py", 
    "first_line": 38, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.dialogs.mentor_assignment_dialog.IItemsCache.update

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.dialogs.mentor_assignment_dialog.IItemsCache", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "updateReason", 
      "diff", 
      "notify", 
      "callback"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      "True", 
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/shared/__init__.py", 
    "first_line": 34, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.dialogs.mentor_assignment_dialog.IItemsCache.waitForSync

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.dialogs.mentor_assignment_dialog.IItemsCache"
}

### gui.impl.lobby.crew.dialogs.mentor_assignment_dialog.MentorAssignmentDialog

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 26, 
  "attribute_names": [
    "LAYOUT_ID", 
    "VIEW_MODEL", 
    "_MentorAssignmentDialog__getSkillLevel", 
    "_MentorAssignmentDialog__loseXp", 
    "_MentorAssignmentDialog__onInputChange", 
    "_MentorAssignmentDialog__sourceTankman", 
    "_MentorAssignmentDialog__targetTankman", 
    "_MentorAssignmentDialog__targetVehicle", 
    "_MentorAssignmentDialog__totalXp", 
    "_MentorAssignmentDialog__updateSubmitButton", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_appLoader", 
    "_finalize", 
    "_getEvents", 
    "_itemsCache", 
    "_itemsFactory", 
    "_onLoaded", 
    "_onLoading", 
    "_toolTipMgr", 
    "_updateData", 
    "createToolTip", 
    "createToolTipContent", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.lobby.crew.dialogs.base_crew_dialog_template_view.BaseCrewDialogTemplateView"
  ]
}

### gui.impl.lobby.crew.dialogs.mentor_assignment_dialog.MentorAssignmentDialog._MentorAssignmentDialog__getSkillLevel

- Kind: method
- Signature: (self, isDonor, skillName, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.dialogs.mentor_assignment_dialog.MentorAssignmentDialog", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "isDonor", 
      "skillName", 
      "event"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/dialogs/mentor_assignment_dialog.py", 
    "first_line": 184, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.dialogs.mentor_assignment_dialog.MentorAssignmentDialog._MentorAssignmentDialog__onInputChange

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.dialogs.mentor_assignment_dialog.MentorAssignmentDialog", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/dialogs/mentor_assignment_dialog.py", 
    "first_line": 176, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.dialogs.mentor_assignment_dialog.MentorAssignmentDialog._MentorAssignmentDialog__updateSubmitButton

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.dialogs.mentor_assignment_dialog.MentorAssignmentDialog", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "isDisabled"
    ], 
    "code_flags": 67, 
    "defaults": [
      "True"
    ], 
    "filename": "scripts/client/gui/impl/lobby/crew/dialogs/mentor_assignment_dialog.py", 
    "first_line": 180, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.dialogs.mentor_assignment_dialog.MentorAssignmentDialog._finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.dialogs.mentor_assignment_dialog.MentorAssignmentDialog", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/dialogs/mentor_assignment_dialog.py", 
    "first_line": 169, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.dialogs.mentor_assignment_dialog.MentorAssignmentDialog._getEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.dialogs.mentor_assignment_dialog.MentorAssignmentDialog", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/dialogs/mentor_assignment_dialog.py", 
    "first_line": 142, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.dialogs.mentor_assignment_dialog.MentorAssignmentDialog._onLoaded

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.dialogs.mentor_assignment_dialog.MentorAssignmentDialog", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 79, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/dialogs/mentor_assignment_dialog.py", 
    "first_line": 165, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.impl.lobby.crew.dialogs.mentor_assignment_dialog.MentorAssignmentDialog._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.dialogs.mentor_assignment_dialog.MentorAssignmentDialog", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 79, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/dialogs/mentor_assignment_dialog.py", 
    "first_line": 147, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.impl.lobby.crew.dialogs.mentor_assignment_dialog.MentorAssignmentDialog._updateData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.dialogs.mentor_assignment_dialog.MentorAssignmentDialog", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/dialogs/mentor_assignment_dialog.py", 
    "first_line": 119, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.dialogs.mentor_assignment_dialog.MentorAssignmentDialog.createToolTip

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.dialogs.mentor_assignment_dialog.MentorAssignmentDialog", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/dialogs/mentor_assignment_dialog.py", 
    "first_line": 80, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.dialogs.mentor_assignment_dialog.MentorAssignmentDialog.createToolTipContent

- Kind: method
- Signature: (self, event, contentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.dialogs.mentor_assignment_dialog.MentorAssignmentDialog", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "event", 
      "contentID"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/dialogs/mentor_assignment_dialog.py", 
    "first_line": 104, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.dialogs.mentor_assignment_dialog.MentorAssignmentDialog.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.dialogs.mentor_assignment_dialog.MentorAssignmentDialog"
}

### gui.impl.lobby.crew.dialogs.mentor_assignment_dialog.MentorAssignmentDialogModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 18, 
  "attribute_names": [
    "_initialize", 
    "getIsConfirmRequire", 
    "getIsSourceMaxXp", 
    "getIsTargetMaxXp", 
    "getNation", 
    "getSourceTankmanType", 
    "getTargetTankmanType", 
    "getXpLose", 
    "getXpTransfer", 
    "onInputChange", 
    "setIsConfirmRequire", 
    "setIsSourceMaxXp", 
    "setIsTargetMaxXp", 
    "setNation", 
    "setXpLose", 
    "setXpTransfer", 
    "sourceTankman", 
    "targetTankman"
  ], 
  "bases": [
    "gui.impl.gen.view_models.views.dialogs.dialog_template_view_model.DialogTemplateViewModel"
  ]
}

### gui.impl.lobby.crew.dialogs.mentor_assignment_dialog.MentorAssignmentDialogModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.dialogs.mentor_assignment_dialog.MentorAssignmentDialogModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/crew/dialogs/mentor_assignment_dialog_model.py", 
    "first_line": 89, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.dialogs.mentor_assignment_dialog.MentorAssignmentDialogModel.getIsConfirmRequire

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.dialogs.mentor_assignment_dialog.MentorAssignmentDialogModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/crew/dialogs/mentor_assignment_dialog_model.py", 
    "first_line": 65, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.dialogs.mentor_assignment_dialog.MentorAssignmentDialogModel.getIsSourceMaxXp

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.dialogs.mentor_assignment_dialog.MentorAssignmentDialogModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/crew/dialogs/mentor_assignment_dialog_model.py", 
    "first_line": 73, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.dialogs.mentor_assignment_dialog.MentorAssignmentDialogModel.getIsTargetMaxXp

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.dialogs.mentor_assignment_dialog.MentorAssignmentDialogModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/crew/dialogs/mentor_assignment_dialog_model.py", 
    "first_line": 81, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.dialogs.mentor_assignment_dialog.MentorAssignmentDialogModel.getNation

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.dialogs.mentor_assignment_dialog.MentorAssignmentDialogModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/crew/dialogs/mentor_assignment_dialog_model.py", 
    "first_line": 41, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.dialogs.mentor_assignment_dialog.MentorAssignmentDialogModel.getSourceTankmanType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.dialogs.mentor_assignment_dialog.MentorAssignmentDialogModel", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/crew/dialogs/mentor_assignment_dialog_model.py", 
    "first_line": 28, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.dialogs.mentor_assignment_dialog.MentorAssignmentDialogModel.getTargetTankmanType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.dialogs.mentor_assignment_dialog.MentorAssignmentDialogModel", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/crew/dialogs/mentor_assignment_dialog_model.py", 
    "first_line": 37, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.dialogs.mentor_assignment_dialog.MentorAssignmentDialogModel.getXpLose

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.dialogs.mentor_assignment_dialog.MentorAssignmentDialogModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/crew/dialogs/mentor_assignment_dialog_model.py", 
    "first_line": 57, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.dialogs.mentor_assignment_dialog.MentorAssignmentDialogModel.getXpTransfer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.dialogs.mentor_assignment_dialog.MentorAssignmentDialogModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/crew/dialogs/mentor_assignment_dialog_model.py", 
    "first_line": 49, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.dialogs.mentor_assignment_dialog.MentorAssignmentDialogModel.setIsConfirmRequire

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.dialogs.mentor_assignment_dialog.MentorAssignmentDialogModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/crew/dialogs/mentor_assignment_dialog_model.py", 
    "first_line": 69, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.dialogs.mentor_assignment_dialog.MentorAssignmentDialogModel.setIsSourceMaxXp

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.dialogs.mentor_assignment_dialog.MentorAssignmentDialogModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/crew/dialogs/mentor_assignment_dialog_model.py", 
    "first_line": 77, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.dialogs.mentor_assignment_dialog.MentorAssignmentDialogModel.setIsTargetMaxXp

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.dialogs.mentor_assignment_dialog.MentorAssignmentDialogModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/crew/dialogs/mentor_assignment_dialog_model.py", 
    "first_line": 85, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.dialogs.mentor_assignment_dialog.MentorAssignmentDialogModel.setNation

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.dialogs.mentor_assignment_dialog.MentorAssignmentDialogModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/crew/dialogs/mentor_assignment_dialog_model.py", 
    "first_line": 45, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.dialogs.mentor_assignment_dialog.MentorAssignmentDialogModel.setXpLose

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.dialogs.mentor_assignment_dialog.MentorAssignmentDialogModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/crew/dialogs/mentor_assignment_dialog_model.py", 
    "first_line": 61, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.dialogs.mentor_assignment_dialog.MentorAssignmentDialogModel.setXpTransfer

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.dialogs.mentor_assignment_dialog.MentorAssignmentDialogModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/crew/dialogs/mentor_assignment_dialog_model.py", 
    "first_line": 53, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.dialogs.mentor_assignment_dialog.MentorAssignmentDialogModel.sourceTankman

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.dialogs.mentor_assignment_dialog.MentorAssignmentDialogModel"
}

### gui.impl.lobby.crew.dialogs.mentor_assignment_dialog.MentorAssignmentDialogModel.targetTankman

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.dialogs.mentor_assignment_dialog.MentorAssignmentDialogModel"
}

### gui.impl.lobby.crew.dialogs.mentor_assignment_dialog.SOUNDS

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

### gui.impl.lobby.crew.dialogs.mentor_assignment_dialog.TOOLTIPS_CONSTANTS

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 415, 
  "attribute_names": [
    "ACCOUNT_COMPLETION", 
    "ACCOUNT_COMPLETION_SET", 
    "ACHIEVEMENT", 
    "ACHIEVEMENTS_SET", 
    "ACHIEVEMENT_ATTR", 
    "ACHIEVEMENT_UI", 
    "ACTION_PRICE", 
    "ACTION_SLOT_PRICE", 
    "ADDITIONAL_AWARDS", 
    "ADDITIONAL_REWARDS", 
    "ADVENT_CALENDAR_CUSTOMIZATION_ITEM", 
    "ADVENT_CALENDAR_SET", 
    "ADVENT_CALENDAR_TANKMAN_NOT_RECRUITED", 
    "AMMUNITION_EMPTY_SLOT", 
    "ARMOR_INSPECTOR_SHELL", 
    "AWARD_BATTLE_BOOSTER", 
    "AWARD_DEMOUNT_KIT", 
    "AWARD_MODULE", 
    "AWARD_SHELL", 
    "AWARD_VEHICLE", 
    "BADGE", 
    "BADGES_SET", 
    "BADGES_SUFFIX_ITEM", 
    "BADGES_SUFFIX_ITEM_UI", 
    "BADGES_SUFFIX_RANKED_ITEM", 
    "BADGES_SUFFIX_RANKED_ITEM_UI", 
    "BADGE_LOYAL_SERVICE", 
    "BASE_VEHICLE_PARAMETERS", 
    "BATTLE_BLOCK_TOOLTIPS", 
    "BATTLE_BOOSTER_BLOCK", 
    "BATTLE_BOOSTER_COMPARE", 
    "BATTLE_CONSUMABLE", 
    "BATTLE_OPT_DEVICE", 
    "BATTLE_OPT_DEVICE_UI", 
    "BATTLE_PASS_GIFT_TOKEN", 
    "BATTLE_PASS_GIFT_TOKEN_UI", 
    "BATTLE_PASS_POINTS", 
    "BATTLE_PASS_SET", 
    "BATTLE_PASS_VEHICLE_POINTS", 
    "BATTLE_ROYALE_BATTLE_PROGRESSION", 
    "BATTLE_ROYALE_COMPLETED_QUESTS_INFO", 
    "BATTLE_ROYALE_MODULES", 
    "BATTLE_ROYALE_MODULES_HANGAR", 
    "BATTLE_ROYALE_SELECTOR_CALENDAR_INFO", 
    "BATTLE_ROYALE_TANKMAN", 
    "BATTLE_STATS_ACHIEVS", 
    "BATTLE_STATS_MARKS_ON_GUN_ACHIEVEMENT", 
    "BLOCKS_DEFAULT_UI", 
    "BLUEPRINTS_SET", 
    "BLUEPRINT_CONVERT_INFO", 
    "BLUEPRINT_EMPTY_SLOT_INFO", 
    "BLUEPRINT_EMPTY_SLOT_UI", 
    "BLUEPRINT_FRAGMENT_INFO", 
    "BLUEPRINT_FRAGMENT_UI", 
    "BLUEPRINT_INFO", 
    "BLUEPRINT_RANDOM_INFO", 
    "BLUEPRINT_RANDOM_NATIONAL_INFO", 
    "BLUEPRINT_UI", 
    "BOOSTER", 
    "BOOSTERS_BOOSTER_INFO", 
    "BOOSTERS_BOOSTER_INFO_UI", 
    "BOOSTERS_QUESTS", 
    "BOOSTERS_SET", 
    "BPCOIN_INFO", 
    "BRCOIN_INFO_FULL_SCREEN", 
    "CAROUSEL_VEHICLE", 
    "CLAN_COMMON_INFO", 
    "CLAN_COMMON_INFO_UI", 
    "CLAN_INFO", 
    "CLAN_INFO_UI", 
    "CLAN_PROFILE_FORT_BUILDING", 
    "CLAN_PROFILE_FORT_BUILDING_UI", 
    "CLAN_PROFILE_REQUEST_ACCPETED", 
    "CLAN_PROFILE_REQUEST_DECLINED", 
    "CLAN_PROFILE_REQUEST_EXPIRED", 
    "CLAN_RESERVE_INFO", 
    "COLLECTION_ITEM", 
    "COLUMN_FIELDS_UI", 
    "COMMANDER_BONUS", 
    "COMMON_SET", 
    "COMPARE_MODULE", 
    "COMPARE_SHELL", 
    "COMPARE_SLOT_MODULE", 
    "COMPLEX", 
    "COMPLEX_UI", 
    "CONTACT", 
    "CONTACT_UI", 
    "CONTEXT_VEHICLE_MODULE", 
    "CREDITS_INFO", 
    "CREDITS_INFO_FULL_SCREEN", 
    "CREDITS_INFO_SIMPLE", 
    "CREDITS_STATS", 
    "CREDITS_STATS_FULL_SCREEN", 
    "CREW_BOOK", 
    "CREW_BOOK_SET", 
    "CREW_BUNDLE_SET", 
    "CREW_PERK_ALT_GF", 
    "CREW_PERK_GF", 
    "CREW_SKILL_UNTRAINED", 
    "CREW_SKIN", 
    "CREW_SKIN_SET", 
    "CRYSTAL_INFO", 
    "CRYSTAL_INFO_FULL_SCREEN", 
    "CRYSTAL_INFO_SIMPLE", 
    "CUSTOMIZATION_ITEM_UI", 
    "CUSTOMIZATION_SET", 
    "CYBER_SPORT_SELECTED_VEHICLE", 
    "CYBER_SPORT_SET", 
    "CYBER_SPORT_SLOT", 
    "CYBER_SPORT_SLOT_SELECTED", 
    "CYBER_SPORT_TEAM", 
    "CYBER_SPORT_UNIT_LEVEL", 
    "CYBER_SPORT_VEHICLE_NOT_READY", 
    "DEFAULT", 
    "DEFAULT_BATTLE_BOOSTER", 
    "DEFAULT_CREW_MEMBER", 
    "DEFAULT_MODULE", 
    "DEFAULT_SHELL", 
    "DEMOUNT_KIT_SET", 
    "DEVELOPMENT_SET", 
    "DIRECT_MODULE", 
    "DOG_TAGS_INFO", 
    "DOG_TAGS_INFO_UI", 
    "EASY_TANK_EQUIP_VEHICLE_ADVANCED_PARAMETERS", 
    "EFFICIENCY_PARAM", 
    "ELEN_SET", 
    "EMPTY_SKILL_GF", 
    "ENVIRONMENT", 
    "ENVIRONMENT_UI", 
    "EPIC_AWARD_BATTLE_BOOSTER", 
    "EPIC_BATTLE_CALENDAR_INFO", 
    "EPIC_BATTLE_COMPLETED_QUESTS_INFO", 
    "EPIC_BATTLE_INSTRUCTION_TOOLTIP", 
    "EPIC_BATTLE_RECERTIFICATION_FORM_TOOLTIP", 
    "EPIC_BATTLE_SELECTOR_INFO", 
    "EPIC_BATTLE_WIDGET_INFO", 
    "EPIC_QUESTS_PREVIEW", 
    "EPIC_RANK_UNLOCK_INFO", 
    "EPIC_SKILL_INFO", 
    "EPIC_SKILL_SLOT_INFO", 
    "EPIC_SKILL_SLOT_SETUP_INFO", 
    "EQUIPMENT_UI", 
    "EQUIP_COIN_INFO", 
    "EQUIP_COIN_INFO_FULL_SCREEN", 
    "EVENT_BOARDS_BADGE", 
    "EVENT_BOARDS_BADGES_GROUP", 
    "EVENT_COIN_INFO", 
    "EVENT_QUESTS_PREVIEW", 
    "EXCHANGE_RATE_DISCOUNT_INFO", 
    "EXCHANGE_RATE_LIMITED_DISCOUNT_INFO", 
    "EXTENDED_AWARD_VEHICLE", 
    "FINAL_STSTS_UI", 
    "FORT_CONSUMABLE_ORDER", 
    "FORT_DIVISION", 
    "FORT_DIVISION_UI", 
    "FORT_POPOVER_DEFRESPROGRESS", 
    "FORT_POPOVER_DEFRESPROGRESS_UI", 
    "FORT_SORTIE", 
    "FORT_SORTIE_SERVER_LIMIT", 
    "FORT_SORTIE_SERVER_LIMIT_UI", 
    "FORT_SORTIE_SET", 
    "FORT_SORTIE_SLOT", 
    "FORT_SORTIE_TIME_LIMIT", 
    "FORT_SORTIE_TIME_LIMIT_UI", 
    "FORT_SORTIE_UI", 
    "FORT_WRONG_TIME", 
    "FREEXP_INFO", 
    "FREEXP_INFO_FULL_SCREEN", 
    "FREEXP_INFO_SIMPLE", 
    "FREE_SHEET", 
    "FREE_SHEET_NOT_ENOUGH", 
    "FREE_SHEET_RETURN", 
    "FREE_SHEET_USED", 
    "FRONTLINE_BATTLE_ABILITY", 
    "FRONTLINE_BATTLE_SET", 
    "FRONTLINE_COUPON", 
    "FRONTLINE_LOBBY_SET", 
    "FRONTLINE_PRICE_DISCOUNT", 
    "FRONTLINE_RANDOM_RESERVE", 
    "FRONTLINE_RANK", 
    "GF_TEST_TOOLTIP", 
    "GLOBAL_RATING", 
    "GOLD_ALTERNATIVE_INFO", 
    "GOLD_ALTERNATIVE_STATS", 
    "GOLD_INFO", 
    "GOLD_INFO_FULL_SCREEN", 
    "GOLD_INFO_SIMPLE", 
    "GOLD_STATS", 
    "GOLD_STATS_FULL_SCREEN", 
    "HANGAR_CARD_MODULE", 
    "HANGAR_CAROUSEL_VEHICLE", 
    "HANGAR_MODULE", 
    "HANGAR_SHELL", 
    "HANGAR_SLOT_MODULE", 
    "HANGAR_SLOT_SPEC", 
    "HANGAR_TUTORIAL_AMMUNITION", 
    "HANGAR_TUTORIAL_AMMUNITION_UI", 
    "HANGAR_TUTORIAL_CUSTOMIZATION_TYPES", 
    "HANGAR_TUTORIAL_CUSTOMIZATION_TYPES_UI", 
    "HANGAR_TUTORIAL_EQUPMENT", 
    "HANGAR_TUTORIAL_EQUPMENT_UI", 
    "HANGAR_TUTORIAL_PERSONAL_CASE_ADDITIONAL", 
    "HANGAR_TUTORIAL_PERSONAL_CASE_ADDITIONAL_UI", 
    "HANGAR_TUTORIAL_PERSONAL_CASE_FREE_SKILLS", 
    "HANGAR_TUTORIAL_PERSONAL_CASE_FREE_SKILLS_UI", 
    "HANGAR_TUTORIAL_PERSONAL_CASE_PERKS", 
    "HANGAR_TUTORIAL_PERSONAL_CASE_PERKS_UI", 
    "HANGAR_TUTORIAL_PERSONAL_CASE_SKILLS", 
    "HANGAR_TUTORIAL_PERSONAL_CASE_SKILLS_UI", 
    "HEADER_BUTTON_INFO", 
    "HISTORICAL_VEHICLE", 
    "IGR_INFO", 
    "IGR_INFO_UI", 
    "INBLOCKS_DEFAULT_UI", 
    "INVENTORY_BATTLE_BOOSTER", 
    "INVENTORY_MODULE", 
    "INVENTORY_SHELL", 
    "INVENTORY_VEHICLE", 
    "LADDER", 
    "LADDER_REGULATIONS", 
    "LADDER_REGULATIONS_UI", 
    "LADDER_UI", 
    "MAP", 
    "MAPBOX_CALENDAR", 
    "MAPBOX_CALENDAR_DAY", 
    "MAPBOX_LOBBY_SET", 
    "MAPBOX_PROGRESSION_PREVIEW", 
    "MAPBOX_SELECTOR_INFO", 
    "MAP_SMALL", 
    "MAP_SMALL_UI", 
    "MAP_UI", 
    "MARATHON_QUESTS_PREVIEW", 
    "MARATHON_SET", 
    "MARKS_ON_GUN_ACHIEVEMENT", 
    "MARKS_ON_GUN_UI", 
    "MARK_OF_MASTERY", 
    "MARK_OF_MASTERY_UI", 
    "MENTOR_ASSIGNMENT", 
    "MENTOR_LICENSE", 
    "MISSIONS_TOKEN", 
    "MISSIONS_TOKEN_UI", 
    "MISSION_VEHICLE", 
    "MISSION_VEHICLE_TYPE", 
    "NATION_CHANGE_BATTLE_BOOSTER", 
    "NATION_CHANGE_HANGAR_MODULE", 
    "NATION_CHANGE_HANGAR_SHELL", 
    "NOT_ENOUGH_MONEY", 
    "OLD_RESERVE_MODULE", 
    "OPERATION", 
    "OPERATIONS_CHAIN_DETAILS", 
    "OPERATION_POSTPONED", 
    "OPTDEV_SLOT_STATE_ACTIVE_SELECTED", 
    "OPTDEV_SLOT_STATE_EMPTY", 
    "OPTDEV_SLOT_STATE_EMPTY_SELECTED", 
    "OPT_DEVICE_EMPTY_SLOT", 
    "PACK_RENT_VEHICLES", 
    "PERSONAL_MISSIONS_MAP_REGION", 
    "PERSONAL_MISSIONS_POINTS", 
    "PERSONAL_MISSIONS_TANKMODULE", 
    "PERSONAL_MISSIONS_TANKWOMAN", 
    "PERSONAL_MISSION_INFO", 
    "PERSONAL_MISSION_OPERATION_DISABLED", 
    "PERSONAL_MISSION_SET", 
    "PERSONAL_QUESTS_PREVIEW", 
    "PERSONAL_RESERVES_WIDGET", 
    "PREVIEW_MODULE", 
    "PRICE_DISCOUNT", 
    "PRIVATE_QUESTS_CHAIN", 
    "PRIVATE_QUESTS_FALLOUT_TILE", 
    "PRIVATE_QUESTS_FEMALE_TANKMAN_AWARD", 
    "PRIVATE_QUESTS_TILE", 
    "PRIVATE_QUESTS_TOKENS_AWARD", 
    "PRIVATE_QUESTS_UI", 
    "QUESTS_PREVIEW", 
    "QUESTS_SET", 
    "QUESTS_VEHICLE_BONUS

### gui.impl.lobby.crew.dialogs.mentor_assignment_dialog.TooltipConstants

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 16, 
  "attribute_names": [
    "ACHIEVEMENT", 
    "COMMANDER_BONUS", 
    "CREW_SKILL_UNTRAINED", 
    "DIRECTIVE", 
    "MENTOR_ASSIGNMENT", 
    "MENTOR_FULLY_TRAINED", 
    "SKILL", 
    "SKILLS_EFFICIENCY", 
    "SKILL_ALT", 
    "SKIN", 
    "TANKMAN", 
    "TANKMAN_NOT_RECRUITED", 
    "UNIQUE_VOICEOVER_WITCHES", 
    "VEHICLE_CREW_MEMBER_IN_HANGAR", 
    "VEHICLE_PREVIEW_CREW_MEMBER", 
    "_initialize"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

### gui.impl.lobby.crew.dialogs.mentor_assignment_dialog.TooltipConstants._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.dialogs.mentor_assignment_dialog.TooltipConstants", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/crew/common/tooltip_constants.py", 
    "first_line": 37, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.dialogs.mentor_assignment_dialog._packTankman

- Kind: function
- Signature: (vmTankman, guiTankman)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "vmTankman", 
      "guiTankman"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/dialogs/mentor_assignment_dialog.py", 
    "first_line": 34, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.dialogs.mentor_assignment_dialog.crewMemberRealSkillLevel

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "vehicle", 
      "skillName", 
      "commonWithIncrease", 
      "skipIrrelevantState", 
      "shouldIncrease"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "True", 
      "False", 
      "True"
    ], 
    "filename": "scripts/client/gui/shared/gui_items/Tankman.py", 
    "first_line": 1213, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.dialogs.mentor_assignment_dialog.getTankmanIndex

- Kind: function
- Signature: (vehicle, slotIdx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "vehicle", 
      "slotIdx"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 3211, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.dialogs.mentor_assignment_dialog.packBaseTankman

- Kind: function
- Signature: (vmTankman, tankman)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "vmTankman", 
      "tankman"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/auxiliary/tankman_operations.py", 
    "first_line": 323, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.dialogs.mentor_assignment_dialog.setTmanMajorSkillsModel

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 6, 
    "argument_names": [
      "listVM", 
      "tman", 
      "useOnlyFull", 
      "possibleSkillsLevels", 
      "customCrewName", 
      "isRecruit"
    ], 
    "code_flags": 67, 
    "defaults": [
      "False", 
      "", 
      "", 
      "False"
    ], 
    "filename": "scripts/client/gui/impl/lobby/crew/crew_helpers/model_setters.py", 
    "first_line": 132, 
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

- gui.impl.lobby.crew.dialogs.mentor_assignment_dialog.BaseCrewDialogTemplateView — DECLARES_METHOD → gui.impl.lobby.crew.dialogs.mentor_assignment_dialog.BaseCrewDialogTemplateView._closeClickHandler (Runtime class dictionary)
- gui.impl.lobby.crew.dialogs.mentor_assignment_dialog.BaseCrewDialogTemplateView — INHERITS → gui.impl.dialogs.dialog_template.DialogTemplateView (Runtime class __bases__)
- gui.impl.lobby.crew.dialogs.mentor_assignment_dialog.CancelButton — INHERITS → gui.impl.dialogs.dialog_template_button.ButtonPresenter (Runtime class __bases__)
- gui.impl.lobby.crew.dialogs.mentor_assignment_dialog.ConfirmButton — INHERITS → gui.impl.dialogs.dialog_template_button.ButtonPresenter (Runtime class __bases__)
- gui.impl.lobby.crew.dialogs.mentor_assignment_dialog.DialogButtons — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.impl.lobby.crew.dialogs.mentor_assignment_dialog.DisplayFlags — INHERITS → enum.Enum (Runtime class __bases__)
- gui.impl.lobby.crew.dialogs.mentor_assignment_dialog.EmptySkillTooltip — DECLARES_METHOD → gui.impl.lobby.crew.dialogs.mentor_assignment_dialog.EmptySkillTooltip._onLoading (Runtime class dictionary)
- gui.impl.lobby.crew.dialogs.mentor_assignment_dialog.EmptySkillTooltip — DECLARES_PROPERTY → gui.impl.lobby.crew.dialogs.mentor_assignment_dialog.EmptySkillTooltip.viewModel (Runtime property descriptor)
- gui.impl.lobby.crew.dialogs.mentor_assignment_dialog.EmptySkillTooltip — INHERITS → gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- gui.impl.lobby.crew.dialogs.mentor_assignment_dialog.IAppLoader — DECLARES_METHOD → gui.impl.lobby.crew.dialogs.mentor_assignment_dialog.IAppLoader.attachCursor (Runtime class dictionary)
- gui.impl.lobby.crew.dialogs.mentor_assignment_dialog.IAppLoader — DECLARES_METHOD → gui.impl.lobby.crew.dialogs.mentor_assignment_dialog.IAppLoader.changeSpace (Runtime class dictionary)
- gui.impl.lobby.crew.dialogs.mentor_assignment_dialog.IAppLoader — DECLARES_METHOD → gui.impl.lobby.crew.dialogs.mentor_assignment_dialog.IAppLoader.createBattle (Runtime class dictionary)
- gui.impl.lobby.crew.dialogs.mentor_assignment_dialog.IAppLoader — DECLARES_METHOD → gui.impl.lobby.crew.dialogs.mentor_assignment_dialog.IAppLoader.createLobby (Runtime class dictionary)
- gui.impl.lobby.crew.dialogs.mentor_assignment_dialog.IAppLoader — DECLARES_METHOD → gui.impl.lobby.crew.dialogs.mentor_assignment_dialog.IAppLoader.destroyBattle (Runtime class dictionary)
- gui.impl.lobby.crew.dialogs.mentor_assignment_dialog.IAppLoader — DECLARES_METHOD → gui.impl.lobby.crew.dialogs.mentor_assignment_dialog.IAppLoader.destroyLobby (Runtime class dictionary)
- gui.impl.lobby.crew.dialogs.mentor_assignment_dialog.IAppLoader — DECLARES_METHOD → gui.impl.lobby.crew.dialogs.mentor_assignment_dialog.IAppLoader.detachCursor (Runtime class dictionary)
- gui.impl.lobby.crew.dialogs.mentor_assignment_dialog.IAppLoader — DECLARES_METHOD → gui.impl.lobby.crew.dialogs.mentor_assignment_dialog.IAppLoader.fini (Runtime class dictionary)
- gui.impl.lobby.crew.dialogs.mentor_assignment_dialog.IAppLoader — DECLARES_METHOD → gui.impl.lobby.crew.dialogs.mentor_assignment_dialog.IAppLoader.getApp (Runtime class dictionary)
- gui.impl.lobby.crew.dialogs.mentor_assignment_dialog.IAppLoader — DECLARES_METHOD → gui.impl.lobby.crew.dialogs.mentor_assignment_dialog.IAppLoader.getAppStateID (Runtime class dictionary)
- gui.impl.lobby.crew.dialogs.mentor_assignment_dialog.IAppLoader — DECLARES_METHOD → gui.impl.lobby.crew.dialogs.mentor_assignment_dialog.IAppLoader.getDefBattleApp (Runtime class dictionary)
- gui.impl.lobby.crew.dialogs.mentor_assignment_dialog.IAppLoader — DECLARES_METHOD → gui.impl.lobby.crew.dialogs.mentor_assignment_dialog.IAppLoader.getDefLobbyApp (Runtime class dictionary)
- gui.impl.lobby.crew.dialogs.mentor_assignment_dialog.IAppLoader — DECLARES_METHOD → gui.impl.lobby.crew.dialogs.mentor_assignment_dialog.IAppLoader.getSpaceID (Runtime class dictionary)
- gui.impl.lobby.crew.dialogs.mentor_assignment_dialog.IAppLoader — DECLARES_METHOD → gui.impl.lobby.crew.dialogs.mentor_assignment_dialog.IAppLoader.getWaitingWorker (Runtime class dictionary)
- gui.impl.lobby.crew.dialogs.mentor_assignment_dialog.IAppLoader — DECLARES_METHOD → gui.impl.lobby.crew.dialogs.mentor_assignment_dialog.IAppLoader.handleKey (Runtime class dictionary)
- gui.impl.lobby.crew.dialogs.mentor_assignment_dialog.IAppLoader — DECLARES_METHOD → gui.impl.lobby.crew.dialogs.mentor_assignment_dialog.IAppLoader.init (Runtime class dictionary)
- gui.impl.lobby.crew.dialogs.mentor_assignment_dialog.IAppLoader — DECLARES_METHOD → gui.impl.lobby.crew.dialogs.mentor_assignment_dialog.IAppLoader.showLobby (Runtime class dictionary)
- gui.impl.lobby.crew.dialogs.mentor_assignment_dialog.IAppLoader — DECLARES_METHOD → gui.impl.lobby.crew.dialogs.mentor_assignment_dialog.IAppLoader.switchAccountEntity (Runtime class dictionary)
- gui.impl.lobby.crew.dialogs.mentor_assignment_dialog.IAppLoader — DECLARES_METHOD → gui.impl.lobby.crew.dialogs.mentor_assignment_dialog.IAppLoader.syncCursor (Runtime class dictionary)
- gui.impl.lobby.crew.dialogs.mentor_assignment_dialog.IAppLoader — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.crew.dialogs.mentor_assignment_dialog.IGuiItemsFactory — DECLARES_METHOD → gui.impl.lobby.crew.dialogs.mentor_assignment_dialog.IGuiItemsFactory.clear (Runtime class dictionary)
- gui.impl.lobby.crew.dialogs.mentor_assignment_dialog.IGuiItemsFactory — DECLARES_METHOD → gui.impl.lobby.crew.dialogs.mentor_assignment_dialog.IGuiItemsFactory.createAccountDossier (Runtime class dictionary)
- gui.impl.lobby.crew.dialogs.mentor_assignment_dialog.IGuiItemsFactory — DECLARES_METHOD → gui.impl.lobby.crew.dialogs.mentor_assignment_dialog.IGuiItemsFactory.createBadge (Runtime class dictionary)
- gui.impl.lobby.crew.dialogs.mentor_assignment_dialog.IGuiItemsFactory — DECLARES_METHOD → gui.impl.lobby.crew.dialogs.mentor_assignment_dialog.IGuiItemsFactory.createCustomization (Runtime class dictionary)
- gui.impl.lobby.crew.dialogs.mentor_assignment_dialog.IGuiItemsFactory — DECLARES_METHOD → gui.impl.lobby.crew.dialogs.mentor_assignment_dialog.IGuiItemsFactory.createEquipment (Runtime class dictionary)
- gui.impl.lobby.crew.dialogs.mentor_assignment_dialog.IGuiItemsFactory — DECLARES_METHOD → gui.impl.lobby.crew.dialogs.mentor_assignment_dialog.IGuiItemsFactory.createGuiItem (Runtime class dictionary)
- gui.impl.lobby.crew.dialogs.mentor_assignment_dialog.IGuiItemsFactory — DECLARES_METHOD → gui.impl.lobby.crew.dialogs.mentor_assignment_dialog.IGuiItemsFactory.createGuiItemFromCompactDescr (Runtime class dictionary)
- gui.impl.lobby.crew.dialogs.mentor_assignment_dialog.IGuiItemsFactory — DECLARES_METHOD → gui.impl.lobby.crew.dialogs.mentor_assignment_dialog.IGuiItemsFactory.createGuiItemsOfSameType (Runtime class dictionary)
- gui.impl.lobby.crew.dialogs.mentor_assignment_dialog.IGuiItemsFactory — DECLARES_METHOD → gui.impl.lobby.crew.dialogs.mentor_assignment_dialog.IGuiItemsFactory.createLootBox (Runtime class dictionary)
- gui.impl.lobby.crew.dialogs.mentor_assignment_dialog.IGuiItemsFactory — DECLARES_METHOD → gui.impl.lobby.crew.dialogs.mentor_assignment_dialog.IGuiItemsFactory.createModuleMechanicItem (Runtime class dictionary)
- gui.impl.lobby.crew.dialogs.mentor_assignment_dialog.IGuiItemsFactory — DECLARES_METHOD → gui.impl.lobby.crew.dialogs.mentor_assignment_dialog.IGuiItemsFactory.createOptionalDevice (Runtime class dictionary)
- gui.impl.lobby.crew.dialogs.mentor_assignment_dialog.IGuiItemsFactory — DECLARES_METHOD → gui.impl.lobby.crew.dialogs.mentor_assignment_dialog.IGuiItemsFactory.createOutfit (Runtime class dictionary)
- gui.impl.lobby.crew.dialogs.mentor_assignment_dialog.IGuiItemsFactory — DECLARES_METHOD → gui.impl.lobby.crew.dialogs.mentor_assignment_dialog.IGuiItemsFactory.createShell (Runtime class dictionary)
- gui.impl.lobby.crew.dialogs.mentor_assignment_dialog.IGuiItemsFactory — DECLARES_METHOD → gui.impl.lobby.crew.dialogs.mentor_assignment_dialog.IGuiItemsFactory.createTankman (Runtime class dictionary)
- gui.impl.lobby.crew.dialogs.mentor_assignment_dialog.IGuiItemsFactory — DECLARES_METHOD → gui.impl.lobby.crew.dialogs.mentor_assignment_dialog.IGuiItemsFactory.createTankmanDossier (Runtime class dictionary)
- gui.impl.lobby.crew.dialogs.mentor_assignment_dialog.IGuiItemsFactory — DECLARES_METHOD → gui.impl.lobby.crew.dialogs.mentor_assignment_dialog.IGuiItemsFactory.createVehPostProgression (Runtime class dictionary)
- gui.impl.lobby.crew.dialogs.mentor_assignment_dialog.IGuiItemsFactory — DECLARES_METHOD → gui.impl.lobby.crew.dialogs.mentor_assignment_dialog.IGuiItemsFactory.createVehicle (Runtime class dictionary)
- gui.impl.lobby.crew.dialogs.mentor_assignment_dialog.IGuiItemsFactory — DECLARES_METHOD → gui.impl.lobby.crew.dialogs.mentor_assignment_dialog.IGuiItemsFactory.createVehicleChassis (Runtime class dictionary)
- gui.impl.lobby.crew.dialogs.mentor_assignment_dialog.IGuiItemsFactory — DECLARES_METHOD → gui.impl.lobby.crew.dialogs.mentor_assignment_dialog.IGuiItemsFactory.createVehicleDossier (Runtime class dictionary)
- gui.impl.lobby.crew.dialogs.mentor_assignment_dialog.IGuiItemsFactory — DECLARES_METHOD → gui.impl.lobby.crew.dialogs.mentor_assignment_dialog.IGuiItemsFactory.createVehicleEngine (Runtime class dictionary)
- gui.impl.lobby.crew.dialogs.mentor_assignment_dialog.IGuiItemsFactory — DECLARES_METHOD → gui.impl.lobby.crew.dialogs.mentor_assignment_dialog.IGuiItemsFactory.createVehicleFuelTank (Runtime class dictionary)
- gui.impl.lobby.crew.dialogs.mentor_assignment_dialog.IGuiItemsFactory — DECLARES_METHOD → gui.impl.lobby.crew.dialogs.mentor_assignment_dialog.IGuiItemsFactory.createVehicleGun (Runtime class dictionary)
- gui.impl.lobby.crew.dialogs.mentor_assignment_dialog.IGuiItemsFactory — DECLARES_METHOD → gui.impl.lobby.crew.dialogs.mentor_assignment_dialog.IGuiItemsFactory.createVehicleMechanicItem (Runtime class dictionary)
- gui.impl.lobby.crew.dialogs.mentor_assignment_dialog.IGuiItemsFactory — DECLARES_METHOD → gui.impl.lobby.crew.dialogs.mentor_assignment_dialog.IGuiItemsFactory.createVehicleRadio (Runtime class dictionary)
- gui.impl.lobby.crew.dialogs.mentor_assignment_dialog.IGuiItemsFactory — DECLARES_METHOD → gui.impl.lobby.crew.dialogs.mentor_assignment_dialog.IGuiItemsFactory.createVehicleTurret (Runtime class dictionary)
- gui.impl.lobby.crew.dialogs.mentor_assignment_dialog.IGuiItemsFactory — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.crew.dialogs.mentor_assignment_dialog.IItemsCache — DECLARES_METHOD → gui.impl.lobby.crew.dialogs.mentor_assignment_dialog.IItemsCache.fini (Runtime class dictionary)
- gui.impl.lobby.crew.dialogs.mentor_assignment_dialog.IItemsCache — DECLARES_METHOD → gui.impl.lobby.crew.dialogs.mentor_assignment_dialog.IItemsCache.init (Runtime class dictionary)
- gui.impl.lobby.crew.dialogs.mentor_assignment_dialog.IItemsCache — DECLARES_METHOD → gui.impl.lobby.crew.dialogs.mentor_assignment_dialog.IItemsCache.onDisconnected (Runtime class dictionary)
- gui.impl.lobby.crew.dialogs.mentor_assignment_dialog.IItemsCache — DECLARES_METHOD → gui.impl.lobby.crew.dialogs.mentor_assignment_dialog.IItemsCache.update (Runtime class dictionary)
- gui.impl.lobby.crew.dialogs.mentor_assignment_dialog.IItemsCache — DECLARES_PROPERTY → gui.impl.lobby.crew.dialogs.mentor_assignment_dialog.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- gui.impl.lobby.crew.dialogs.mentor_assignment_dialog.IItemsCache — DECLARES_PROPERTY → gui.impl.lobby.crew.dialogs.mentor_assignment_dialog.IItemsCache.items (Runtime property descriptor)
- gui.impl.lobby.crew.dialogs.mentor_assignment_dialog.IItemsCache — DECLARES_PROPERTY → gui.impl.lobby.crew.dialogs.mentor_assignment_dialog.IItemsCache.waitForSync (Runtime property descriptor)
- gui.impl.lobby.crew.dialogs.mentor_assignment_dialog.IItemsCache — INHERITS → skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- gui.impl.lobby.crew.dialogs.mentor_assignment_dialog.MentorAssignmentDialogModel — DECLARES_METHOD → gui.impl.lobby.crew.dialogs.mentor_assignment_dialog.MentorAssignmentDialogModel._initialize (Runtime class dictionary)
- gui.impl.lobby.crew.dialogs.mentor_assignment_dialog.MentorAssignmentDialogModel — DECLARES_METHOD → gui.impl.lobby.crew.dialogs.mentor_assignment_dialog.MentorAssignmentDialogModel.getIsConfirmRequire (Runtime class dictionary)
- gui.impl.lobby.crew.dialogs.mentor_assignment_dialog.MentorAssignmentDialogModel — DECLARES_METHOD → gui.impl.lobby.crew.dialogs.mentor_assignment_dialog.MentorAssignmentDialogModel.getIsSourceMaxXp (Runtime class dictionary)
- gui.impl.lobby.crew.dialogs.mentor_assignment_dialog.MentorAssignmentDialogModel — DECLARES_METHOD → gui.impl.lobby.crew.dialogs.mentor_assignment_dialog.MentorAssignmentDialogModel.getIsTargetMaxXp (Runtime class dictionary)
- gui.impl.lobby.crew.dialogs.mentor_assignment_dialog.MentorAssignmentDialogModel — DECLARES_METHOD → gui.impl.lobby.crew.dialogs.mentor_assignment_dialog.MentorAssignmentDialogModel.getNation (Runtime class dictionary)
- gui.impl.lobby.crew.dialogs.mentor_assignment_dialog.MentorAssignmentDialogModel — DECLARES_METHOD → gui.impl.lobby.crew.dialogs.mentor_assignment_dialog.MentorAssignmentDialogModel.getSourceTankmanType (Runtime class dictionary)
- gui.impl.lobby.crew.dialogs.mentor_assignment_dialog.MentorAssignmentDialogModel — DECLARES_METHOD → gui.impl.lobby.crew.dialogs.mentor_assignment_dialog.MentorAssignmentDialogModel.getTargetTankmanType (Runtime class dictionary)
- gui.impl.lobby.crew.dialogs.mentor_assignment_dialog.MentorAssignmentDialogModel — DECLARES_METHOD → gui.impl.lobby.crew.dialogs.mentor_assignment_dialog.MentorAssignmentDialogModel.getXpLose (Runtime class dictionary)
- gui.impl.lobby.crew.dialogs.mentor_assignment_dialog.MentorAssignmentDialogModel — DECLARES_METHOD → gui.impl.lobby.crew.dialogs.mentor_assignment_dialog.MentorAssignmentDialogModel.getXpTransfer (Runtime class dictionary)
- gui.impl.lobby.crew.dialogs.mentor_assignment_dialog.MentorAssignmentDialogModel — DECLARES_METHOD → gui.impl.lobby.crew.dialogs.mentor_assignment_dialog.MentorAssignmentDialogModel.setIsConfirmRequire (Runtime class dictionary)
- gui.impl.lobby.crew.dialogs.mentor_assignment_dialog.MentorAssignmentDialogModel — DECLARES_METHOD → gui.impl.lobby.crew.dialogs.mentor_assignment_dialog.MentorAssignmentDialogModel.setIsSourceMaxXp (Runtime class dictionary)
- gui.impl.lobby.crew.dialogs.mentor_assignment_dialog.MentorAssignmentDialogModel — DECLARES_METHOD → gui.impl.lobby.crew.dialogs.mentor_assignment_dialog.MentorAssignmentDialogModel.setIsTargetMaxXp (Runtime class dictionary)
- gui.impl.lobby.crew.dialogs.mentor_assignment_dialog.MentorAssignmentDialogModel — DECLARES_METHOD → gui.impl.lobby.crew.dialogs.mentor_assignment_dialog.MentorAssignmentDialogModel.setNation (Runtime class dictionary)
- gui.impl.lobby.crew.dialogs.mentor_assignment_dialog.MentorAssignmentDialogModel — DECLARES_METHOD → gui.impl.lobby.crew.dialogs.mentor_assignment_dialog.MentorAssignmentDialogModel.setXpLose (Runtime class dictionary)
- gui.impl.lobby.crew.dialogs.mentor_assignment_dialog.MentorAssignmentDialogModel — DECLARES_METHOD → gui.impl.lobby.crew.dialogs.mentor_assignment_dialog.MentorAssignmentDialogModel.setXpTransfer (Runtime class dictionary)
- gui.impl.lobby.crew.dialogs.mentor_assignment_dialog.MentorAssignmentDialogModel — DECLARES_PROPERTY → gui.impl.lobby.crew.dialogs.mentor_assignment_dialog.MentorAssignmentDialogModel.sourceTankman (Runtime property descriptor)
- gui.impl.lobby.crew.dialogs.mentor_assignment_dialog.MentorAssignmentDialogModel — DECLARES_PROPERTY → gui.impl.lobby.crew.dialogs.mentor_assignment_dialog.MentorAssignmentDialogModel.targetTankman (Runtime property descriptor)
- gui.impl.lobby.crew.dialogs.mentor_assignment_dialog.MentorAssignmentDialogModel — INHERITS → gui.impl.gen.view_models.views.dialogs.dialog_template_view_model.DialogTemplateViewModel (Runtime class __bases__)
- gui.impl.lobby.crew.dialogs.mentor_assignment_dialog.MentorAssignmentDialog — DECLARES_METHOD → gui.impl.lobby.crew.dialogs.mentor_assignment_dialog.MentorAssignmentDialog._MentorAssignmentDialog__getSkillLevel (Runtime class dictionary)
- gui.impl.lobby.crew.dialogs.mentor_assignment_dialog.MentorAssignmentDialog — DECLARES_METHOD → gui.impl.lobby.crew.dialogs.mentor_assignment_dialog.MentorAssignmentDialog._MentorAssignmentDialog__onInputChange (Runtime class dictionary)
- gui.impl.lobby.crew.dialogs.mentor_assignment_dialog.MentorAssignmentDialog — DECLARES_METHOD → gui.impl.lobby.crew.dialogs.mentor_assignment_dialog.MentorAssignmentDialog._MentorAssignmentDialog__updateSubmitButton (Runtime class dictionary)
- gui.impl.lobby.crew.dialogs.mentor_assignment_dialog.MentorAssignmentDialog — DECLARES_METHOD → gui.impl.lobby.crew.dialogs.mentor_assignment_dialog.MentorAssignmentDialog._finalize (Runtime class dictionary)
- gui.impl.lobby.crew.dialogs.mentor_assignment_dialog.MentorAssignmentDialog — DECLARES_METHOD → gui.impl.lobby.crew.dialogs.mentor_assignment_dialog.MentorAssignmentDialog._getEvents (Runtime class dictionary)
- gui.impl.lobby.crew.dialogs.mentor_assignment_dialog.MentorAssignmentDialog — DECLARES_METHOD → gui.impl.lobby.crew.dialogs.mentor_assignment_dialog.MentorAssignmentDialog._onLoaded (Runtime class dictionary)
- gui.impl.lobby.crew.dialogs.mentor_assignment_dialog.MentorAssignmentDialog — DECLARES_METHOD → gui.impl.lobby.crew.dialogs.mentor_assignment_dialog.MentorAssignmentDialog._onLoading (Runtime class dictionary)
- gui.impl.lobby.crew.dialogs.mentor_assignment_dialog.MentorAssignmentDialog — DECLARES_METHOD → gui.impl.lobby.crew.dialogs.mentor_assignment_dialog.MentorAssignmentDialog._updateData (Runtime class dictionary)
- gui.impl.lobby.crew.dialogs.mentor_assignment_dialog.MentorAssignmentDialog — DECLARES_METHOD → gui.impl.lobby.crew.dialogs.mentor_assignment_dialog.MentorAssignmentDialog.createToolTip (Runtime class dictionary)
- gui.impl.lobby.crew.dialogs.mentor_assignment_dialog.MentorAssignmentDialog — DECLARES_METHOD → gui.impl.lobby.crew.dialogs.mentor_assignment_dialog.MentorAssignmentDialog.createToolTipContent (Runtime class dictionary)
- gui.impl.lobby.crew.dialogs.mentor_assignment_dialog.MentorAssignmentDialog — DECLARES_PROPERTY → gui.impl.lobby.crew.dialogs.mentor_assignment_dialog.MentorAssignmentDialog.viewModel (Runtime property descriptor)
- gui.impl.lobby.crew.dialogs.mentor_assignment_dialog.MentorAssignmentDialog — INHERITS → gui.impl.lobby.crew.dialogs.base_crew_dialog_template_view.BaseCrewDialogTemplateView (Runtime class __bases__)
- gui.impl.lobby.crew.dialogs.mentor_assignment_dialog.SOUNDS — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.impl.lobby.crew.dialogs.mentor_assignment_dialog.TOOLTIPS_CONSTANTS — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.crew.dialogs.mentor_assignment_dialog.TooltipConstants — DECLARES_METHOD → gui.impl.lobby.crew.dialogs.mentor_assignment_dialog.TooltipConstants._initialize (Runtime class dictionary)
- gui.impl.lobby.crew.dialogs.mentor_assignment_dialog.TooltipConstants — INHERITS → frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.lobby.crew.dialogs.mentor_assignment_dialog — IMPORTS → SoundGroups (Runtime module namespace reference)
- gui.impl.lobby.crew.dialogs.mentor_assignment_dialog — IMPORTS → helpers.dependency (Runtime module namespace reference)
- gui.impl.lobby.crew.dialogs.mentor_assignment_dialog — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:19:54Z | runtime_introspection | Read-only REPL inventory: 103 symbols and 100 relationships.
