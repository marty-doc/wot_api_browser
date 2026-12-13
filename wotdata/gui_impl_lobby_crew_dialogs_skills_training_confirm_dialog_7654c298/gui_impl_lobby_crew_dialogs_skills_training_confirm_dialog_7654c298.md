# gui.impl.lobby.crew.dialogs.skills_training_confirm_dialog runtime API

- Module: gui.impl.lobby.crew.dialogs.skills_training_confirm_dialog
- Status: runtime_inspected
- Last researched (UTC): 2026-12-12T22:56:35Z
- Symbols: 42
- Resources: 0

## Runtime symbols

### gui.impl.lobby.crew.dialogs.skills_training_confirm_dialog

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 15, 
  "attribute_names": [
    "CancelButton", 
    "ConfirmButton", 
    "DialogTemplateView", 
    "R", 
    "SkillModel", 
    "SkillsTrainingConfirmDialog", 
    "SkillsTrainingConfirmDialogModel", 
    "getTankmanSkill", 
    "skillSimpleModelSetup"
  ]
}

### gui.impl.lobby.crew.dialogs.skills_training_confirm_dialog.CancelButton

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

### gui.impl.lobby.crew.dialogs.skills_training_confirm_dialog.ConfirmButton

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

### gui.impl.lobby.crew.dialogs.skills_training_confirm_dialog.DialogTemplateView

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 34, 
  "attribute_names": [
    "LAYOUT_ID", 
    "VIEW_MODEL", 
    "_DialogTemplateView__appLoader", 
    "_DialogTemplateView__buttonPresenters", 
    "_DialogTemplateView__focusingSystem", 
    "_DialogTemplateView__uniqueID", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_buttonClickHandler", 
    "_closeClickHandler", 
    "_finalize", 
    "_onLoaded", 
    "_onLoading", 
    "_subViews", 
    "addButton", 
    "clearDisplayFlags", 
    "createToolTipContent", 
    "dialogUniqueID", 
    "getButton", 
    "getSubView", 
    "removeBackgroundDimmer", 
    "setBackgroundDimmerAlpha", 
    "setBackgroundImagePath", 
    "setDisplayFlags", 
    "setFocusedIndex", 
    "setSubView", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.lobby.dialogs.full_screen_dialog_view.FullScreenDialogBaseView"
  ]
}

### gui.impl.lobby.crew.dialogs.skills_training_confirm_dialog.DialogTemplateView._buttonClickHandler

- Kind: method
- Signature: (self, args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.dialogs.skills_training_confirm_dialog.DialogTemplateView"
}

### gui.impl.lobby.crew.dialogs.skills_training_confirm_dialog.DialogTemplateView._closeClickHandler

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.dialogs.skills_training_confirm_dialog.DialogTemplateView"
}

### gui.impl.lobby.crew.dialogs.skills_training_confirm_dialog.DialogTemplateView._finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.dialogs.skills_training_confirm_dialog.DialogTemplateView"
}

### gui.impl.lobby.crew.dialogs.skills_training_confirm_dialog.DialogTemplateView._onLoaded

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.dialogs.skills_training_confirm_dialog.DialogTemplateView"
}

### gui.impl.lobby.crew.dialogs.skills_training_confirm_dialog.DialogTemplateView._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.dialogs.skills_training_confirm_dialog.DialogTemplateView"
}

### gui.impl.lobby.crew.dialogs.skills_training_confirm_dialog.DialogTemplateView.addButton

- Kind: method
- Signature: (self, buttonPresenter)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.dialogs.skills_training_confirm_dialog.DialogTemplateView"
}

### gui.impl.lobby.crew.dialogs.skills_training_confirm_dialog.DialogTemplateView.clearDisplayFlags

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.dialogs.skills_training_confirm_dialog.DialogTemplateView"
}

### gui.impl.lobby.crew.dialogs.skills_training_confirm_dialog.DialogTemplateView.createToolTipContent

- Kind: method
- Signature: (self, event, contentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.dialogs.skills_training_confirm_dialog.DialogTemplateView"
}

### gui.impl.lobby.crew.dialogs.skills_training_confirm_dialog.DialogTemplateView.dialogUniqueID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.dialogs.skills_training_confirm_dialog.DialogTemplateView"
}

### gui.impl.lobby.crew.dialogs.skills_training_confirm_dialog.DialogTemplateView.getButton

- Kind: method
- Signature: (self, buttonID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.dialogs.skills_training_confirm_dialog.DialogTemplateView"
}

### gui.impl.lobby.crew.dialogs.skills_training_confirm_dialog.DialogTemplateView.getSubView

- Kind: method
- Signature: (self, placeHolderName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.dialogs.skills_training_confirm_dialog.DialogTemplateView"
}

### gui.impl.lobby.crew.dialogs.skills_training_confirm_dialog.DialogTemplateView.removeBackgroundDimmer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.dialogs.skills_training_confirm_dialog.DialogTemplateView"
}

### gui.impl.lobby.crew.dialogs.skills_training_confirm_dialog.DialogTemplateView.setBackgroundDimmerAlpha

- Kind: method
- Signature: (self, alpha)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.dialogs.skills_training_confirm_dialog.DialogTemplateView"
}

### gui.impl.lobby.crew.dialogs.skills_training_confirm_dialog.DialogTemplateView.setBackgroundImagePath

- Kind: method
- Signature: (self, resourceID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.dialogs.skills_training_confirm_dialog.DialogTemplateView"
}

### gui.impl.lobby.crew.dialogs.skills_training_confirm_dialog.DialogTemplateView.setDisplayFlags

- Kind: method
- Signature: (self, *flags)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.dialogs.skills_training_confirm_dialog.DialogTemplateView"
}

### gui.impl.lobby.crew.dialogs.skills_training_confirm_dialog.DialogTemplateView.setFocusedIndex

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.dialogs.skills_training_confirm_dialog.DialogTemplateView"
}

### gui.impl.lobby.crew.dialogs.skills_training_confirm_dialog.DialogTemplateView.setSubView

- Kind: method
- Signature: (self, placeHolderName, view)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.dialogs.skills_training_confirm_dialog.DialogTemplateView"
}

### gui.impl.lobby.crew.dialogs.skills_training_confirm_dialog.DialogTemplateView.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.dialogs.skills_training_confirm_dialog.DialogTemplateView"
}

### gui.impl.lobby.crew.dialogs.skills_training_confirm_dialog.SkillModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "_initialize", 
    "getBattleBooster", 
    "getIsIrrelevant", 
    "getIsZero", 
    "setBattleBooster", 
    "setIsIrrelevant", 
    "setIsZero"
  ], 
  "bases": [
    "gui.impl.gen.view_models.views.lobby.crew.common.skill.skill_simple_model.SkillSimpleModel"
  ]
}

### gui.impl.lobby.crew.dialogs.skills_training_confirm_dialog.SkillModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.dialogs.skills_training_confirm_dialog.SkillModel"
}

### gui.impl.lobby.crew.dialogs.skills_training_confirm_dialog.SkillModel.getBattleBooster

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.dialogs.skills_training_confirm_dialog.SkillModel"
}

### gui.impl.lobby.crew.dialogs.skills_training_confirm_dialog.SkillModel.getIsIrrelevant

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.dialogs.skills_training_confirm_dialog.SkillModel"
}

### gui.impl.lobby.crew.dialogs.skills_training_confirm_dialog.SkillModel.getIsZero

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.dialogs.skills_training_confirm_dialog.SkillModel"
}

### gui.impl.lobby.crew.dialogs.skills_training_confirm_dialog.SkillModel.setBattleBooster

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.dialogs.skills_training_confirm_dialog.SkillModel"
}

### gui.impl.lobby.crew.dialogs.skills_training_confirm_dialog.SkillModel.setIsIrrelevant

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.dialogs.skills_training_confirm_dialog.SkillModel"
}

### gui.impl.lobby.crew.dialogs.skills_training_confirm_dialog.SkillModel.setIsZero

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.dialogs.skills_training_confirm_dialog.SkillModel"
}

### gui.impl.lobby.crew.dialogs.skills_training_confirm_dialog.SkillsTrainingConfirmDialog

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 20, 
  "attribute_names": [
    "LAYOUT_ID", 
    "VIEW_MODEL", 
    "_SkillsTrainingConfirmDialog__availableSkillsData", 
    "_SkillsTrainingConfirmDialog__isClosed", 
    "_SkillsTrainingConfirmDialog__skillsList", 
    "_SkillsTrainingConfirmDialog__skillsRole", 
    "_SkillsTrainingConfirmDialog__tankman", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_closeClickHandler", 
    "_getAdditionalData", 
    "_onLoading", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.dialogs.dialog_template.DialogTemplateView"
  ]
}

### gui.impl.lobby.crew.dialogs.skills_training_confirm_dialog.SkillsTrainingConfirmDialog._closeClickHandler

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.dialogs.skills_training_confirm_dialog.SkillsTrainingConfirmDialog"
}

### gui.impl.lobby.crew.dialogs.skills_training_confirm_dialog.SkillsTrainingConfirmDialog._getAdditionalData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.dialogs.skills_training_confirm_dialog.SkillsTrainingConfirmDialog"
}

### gui.impl.lobby.crew.dialogs.skills_training_confirm_dialog.SkillsTrainingConfirmDialog._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.dialogs.skills_training_confirm_dialog.SkillsTrainingConfirmDialog"
}

### gui.impl.lobby.crew.dialogs.skills_training_confirm_dialog.SkillsTrainingConfirmDialog.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.dialogs.skills_training_confirm_dialog.SkillsTrainingConfirmDialog"
}

### gui.impl.lobby.crew.dialogs.skills_training_confirm_dialog.SkillsTrainingConfirmDialogModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "_initialize", 
    "getSkillsList", 
    "getSkillsListType", 
    "setSkillsList"
  ], 
  "bases": [
    "gui.impl.gen.view_models.views.dialogs.dialog_template_view_model.DialogTemplateViewModel"
  ]
}

### gui.impl.lobby.crew.dialogs.skills_training_confirm_dialog.SkillsTrainingConfirmDialogModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.dialogs.skills_training_confirm_dialog.SkillsTrainingConfirmDialogModel"
}

### gui.impl.lobby.crew.dialogs.skills_training_confirm_dialog.SkillsTrainingConfirmDialogModel.getSkillsList

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.dialogs.skills_training_confirm_dialog.SkillsTrainingConfirmDialogModel"
}

### gui.impl.lobby.crew.dialogs.skills_training_confirm_dialog.SkillsTrainingConfirmDialogModel.getSkillsListType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.dialogs.skills_training_confirm_dialog.SkillsTrainingConfirmDialogModel"
}

### gui.impl.lobby.crew.dialogs.skills_training_confirm_dialog.SkillsTrainingConfirmDialogModel.setSkillsList

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.dialogs.skills_training_confirm_dialog.SkillsTrainingConfirmDialogModel"
}

### gui.impl.lobby.crew.dialogs.skills_training_confirm_dialog.getTankmanSkill

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.impl.lobby.crew.dialogs.skills_training_confirm_dialog.skillSimpleModelSetup

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- gui.impl.lobby.crew.dialogs.skills_training_confirm_dialog.CancelButton — INHERITS → gui.impl.dialogs.dialog_template_button.ButtonPresenter (Runtime class __bases__)
- gui.impl.lobby.crew.dialogs.skills_training_confirm_dialog.ConfirmButton — INHERITS → gui.impl.dialogs.dialog_template_button.ButtonPresenter (Runtime class __bases__)
- gui.impl.lobby.crew.dialogs.skills_training_confirm_dialog.DialogTemplateView — DECLARES_METHOD → gui.impl.lobby.crew.dialogs.skills_training_confirm_dialog.DialogTemplateView._buttonClickHandler (Runtime class dictionary)
- gui.impl.lobby.crew.dialogs.skills_training_confirm_dialog.DialogTemplateView — DECLARES_METHOD → gui.impl.lobby.crew.dialogs.skills_training_confirm_dialog.DialogTemplateView._closeClickHandler (Runtime class dictionary)
- gui.impl.lobby.crew.dialogs.skills_training_confirm_dialog.DialogTemplateView — DECLARES_METHOD → gui.impl.lobby.crew.dialogs.skills_training_confirm_dialog.DialogTemplateView._finalize (Runtime class dictionary)
- gui.impl.lobby.crew.dialogs.skills_training_confirm_dialog.DialogTemplateView — DECLARES_METHOD → gui.impl.lobby.crew.dialogs.skills_training_confirm_dialog.DialogTemplateView._onLoaded (Runtime class dictionary)
- gui.impl.lobby.crew.dialogs.skills_training_confirm_dialog.DialogTemplateView — DECLARES_METHOD → gui.impl.lobby.crew.dialogs.skills_training_confirm_dialog.DialogTemplateView._onLoading (Runtime class dictionary)
- gui.impl.lobby.crew.dialogs.skills_training_confirm_dialog.DialogTemplateView — DECLARES_METHOD → gui.impl.lobby.crew.dialogs.skills_training_confirm_dialog.DialogTemplateView.addButton (Runtime class dictionary)
- gui.impl.lobby.crew.dialogs.skills_training_confirm_dialog.DialogTemplateView — DECLARES_METHOD → gui.impl.lobby.crew.dialogs.skills_training_confirm_dialog.DialogTemplateView.clearDisplayFlags (Runtime class dictionary)
- gui.impl.lobby.crew.dialogs.skills_training_confirm_dialog.DialogTemplateView — DECLARES_METHOD → gui.impl.lobby.crew.dialogs.skills_training_confirm_dialog.DialogTemplateView.createToolTipContent (Runtime class dictionary)
- gui.impl.lobby.crew.dialogs.skills_training_confirm_dialog.DialogTemplateView — DECLARES_METHOD → gui.impl.lobby.crew.dialogs.skills_training_confirm_dialog.DialogTemplateView.getButton (Runtime class dictionary)
- gui.impl.lobby.crew.dialogs.skills_training_confirm_dialog.DialogTemplateView — DECLARES_METHOD → gui.impl.lobby.crew.dialogs.skills_training_confirm_dialog.DialogTemplateView.getSubView (Runtime class dictionary)
- gui.impl.lobby.crew.dialogs.skills_training_confirm_dialog.DialogTemplateView — DECLARES_METHOD → gui.impl.lobby.crew.dialogs.skills_training_confirm_dialog.DialogTemplateView.removeBackgroundDimmer (Runtime class dictionary)
- gui.impl.lobby.crew.dialogs.skills_training_confirm_dialog.DialogTemplateView — DECLARES_METHOD → gui.impl.lobby.crew.dialogs.skills_training_confirm_dialog.DialogTemplateView.setBackgroundDimmerAlpha (Runtime class dictionary)
- gui.impl.lobby.crew.dialogs.skills_training_confirm_dialog.DialogTemplateView — DECLARES_METHOD → gui.impl.lobby.crew.dialogs.skills_training_confirm_dialog.DialogTemplateView.setBackgroundImagePath (Runtime class dictionary)
- gui.impl.lobby.crew.dialogs.skills_training_confirm_dialog.DialogTemplateView — DECLARES_METHOD → gui.impl.lobby.crew.dialogs.skills_training_confirm_dialog.DialogTemplateView.setDisplayFlags (Runtime class dictionary)
- gui.impl.lobby.crew.dialogs.skills_training_confirm_dialog.DialogTemplateView — DECLARES_METHOD → gui.impl.lobby.crew.dialogs.skills_training_confirm_dialog.DialogTemplateView.setFocusedIndex (Runtime class dictionary)
- gui.impl.lobby.crew.dialogs.skills_training_confirm_dialog.DialogTemplateView — DECLARES_METHOD → gui.impl.lobby.crew.dialogs.skills_training_confirm_dialog.DialogTemplateView.setSubView (Runtime class dictionary)
- gui.impl.lobby.crew.dialogs.skills_training_confirm_dialog.DialogTemplateView — DECLARES_PROPERTY → gui.impl.lobby.crew.dialogs.skills_training_confirm_dialog.DialogTemplateView.dialogUniqueID (Runtime property descriptor)
- gui.impl.lobby.crew.dialogs.skills_training_confirm_dialog.DialogTemplateView — DECLARES_PROPERTY → gui.impl.lobby.crew.dialogs.skills_training_confirm_dialog.DialogTemplateView.viewModel (Runtime property descriptor)
- gui.impl.lobby.crew.dialogs.skills_training_confirm_dialog.DialogTemplateView — INHERITS → gui.impl.lobby.dialogs.full_screen_dialog_view.FullScreenDialogBaseView (Runtime class __bases__)
- gui.impl.lobby.crew.dialogs.skills_training_confirm_dialog.SkillModel — DECLARES_METHOD → gui.impl.lobby.crew.dialogs.skills_training_confirm_dialog.SkillModel._initialize (Runtime class dictionary)
- gui.impl.lobby.crew.dialogs.skills_training_confirm_dialog.SkillModel — DECLARES_METHOD → gui.impl.lobby.crew.dialogs.skills_training_confirm_dialog.SkillModel.getBattleBooster (Runtime class dictionary)
- gui.impl.lobby.crew.dialogs.skills_training_confirm_dialog.SkillModel — DECLARES_METHOD → gui.impl.lobby.crew.dialogs.skills_training_confirm_dialog.SkillModel.getIsIrrelevant (Runtime class dictionary)
- gui.impl.lobby.crew.dialogs.skills_training_confirm_dialog.SkillModel — DECLARES_METHOD → gui.impl.lobby.crew.dialogs.skills_training_confirm_dialog.SkillModel.getIsZero (Runtime class dictionary)
- gui.impl.lobby.crew.dialogs.skills_training_confirm_dialog.SkillModel — DECLARES_METHOD → gui.impl.lobby.crew.dialogs.skills_training_confirm_dialog.SkillModel.setBattleBooster (Runtime class dictionary)
- gui.impl.lobby.crew.dialogs.skills_training_confirm_dialog.SkillModel — DECLARES_METHOD → gui.impl.lobby.crew.dialogs.skills_training_confirm_dialog.SkillModel.setIsIrrelevant (Runtime class dictionary)
- gui.impl.lobby.crew.dialogs.skills_training_confirm_dialog.SkillModel — DECLARES_METHOD → gui.impl.lobby.crew.dialogs.skills_training_confirm_dialog.SkillModel.setIsZero (Runtime class dictionary)
- gui.impl.lobby.crew.dialogs.skills_training_confirm_dialog.SkillModel — INHERITS → gui.impl.gen.view_models.views.lobby.crew.common.skill.skill_simple_model.SkillSimpleModel (Runtime class __bases__)
- gui.impl.lobby.crew.dialogs.skills_training_confirm_dialog.SkillsTrainingConfirmDialogModel — DECLARES_METHOD → gui.impl.lobby.crew.dialogs.skills_training_confirm_dialog.SkillsTrainingConfirmDialogModel._initialize (Runtime class dictionary)
- gui.impl.lobby.crew.dialogs.skills_training_confirm_dialog.SkillsTrainingConfirmDialogModel — DECLARES_METHOD → gui.impl.lobby.crew.dialogs.skills_training_confirm_dialog.SkillsTrainingConfirmDialogModel.getSkillsList (Runtime class dictionary)
- gui.impl.lobby.crew.dialogs.skills_training_confirm_dialog.SkillsTrainingConfirmDialogModel — DECLARES_METHOD → gui.impl.lobby.crew.dialogs.skills_training_confirm_dialog.SkillsTrainingConfirmDialogModel.getSkillsListType (Runtime class dictionary)
- gui.impl.lobby.crew.dialogs.skills_training_confirm_dialog.SkillsTrainingConfirmDialogModel — DECLARES_METHOD → gui.impl.lobby.crew.dialogs.skills_training_confirm_dialog.SkillsTrainingConfirmDialogModel.setSkillsList (Runtime class dictionary)
- gui.impl.lobby.crew.dialogs.skills_training_confirm_dialog.SkillsTrainingConfirmDialogModel — INHERITS → gui.impl.gen.view_models.views.dialogs.dialog_template_view_model.DialogTemplateViewModel (Runtime class __bases__)
- gui.impl.lobby.crew.dialogs.skills_training_confirm_dialog.SkillsTrainingConfirmDialog — DECLARES_METHOD → gui.impl.lobby.crew.dialogs.skills_training_confirm_dialog.SkillsTrainingConfirmDialog._closeClickHandler (Runtime class dictionary)
- gui.impl.lobby.crew.dialogs.skills_training_confirm_dialog.SkillsTrainingConfirmDialog — DECLARES_METHOD → gui.impl.lobby.crew.dialogs.skills_training_confirm_dialog.SkillsTrainingConfirmDialog._getAdditionalData (Runtime class dictionary)
- gui.impl.lobby.crew.dialogs.skills_training_confirm_dialog.SkillsTrainingConfirmDialog — DECLARES_METHOD → gui.impl.lobby.crew.dialogs.skills_training_confirm_dialog.SkillsTrainingConfirmDialog._onLoading (Runtime class dictionary)
- gui.impl.lobby.crew.dialogs.skills_training_confirm_dialog.SkillsTrainingConfirmDialog — DECLARES_PROPERTY → gui.impl.lobby.crew.dialogs.skills_training_confirm_dialog.SkillsTrainingConfirmDialog.viewModel (Runtime property descriptor)
- gui.impl.lobby.crew.dialogs.skills_training_confirm_dialog.SkillsTrainingConfirmDialog — INHERITS → gui.impl.dialogs.dialog_template.DialogTemplateView (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-12T22:56:35Z | runtime_introspection | Read-only REPL inventory: 42 symbols and 39 relationships.
