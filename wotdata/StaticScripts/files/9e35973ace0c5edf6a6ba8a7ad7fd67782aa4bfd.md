# Static script analysis

- Source: scripts/client/gui/impl/dialogs/dialog_template_utils.py
- Source type: loose
- Package: 
- SHA-1: f231e34dee195d09619f8e1ba8fda2fc590c28d8
- Status: **SOURCE_PARSED**
- Module: dialog_template_utils

Static evidence does not prove runtime loading, reachability or safety.

## Module

(No module docstring recorded.)

## Classes, functions, methods and assignments

- toString — function (line 14)
  - Arguments: value
- findDialogTemplatesByUniqueID — function (line 22)
  - Arguments: uniqueID
- findDialogTemplatesByUniqueID.guiLoader — assignment (line 24)
- findDialogTemplatesByUniqueID.predicate — function (line 26)
  - Arguments: view
- checkDialogTemplateIsOpened — function (line 32)
  - Arguments: uniqueID
- closeDialogTemplate — function (line 36)
  - Arguments: uniqueID
- getCurrencyTooltipAlias — function (line 41)
  - Arguments: currency

## Imports and inheritance

- dialog_template_utils -> __future__ (IMPORTS, line 2)
- dialog_template_utils -> typing (IMPORTS, line 3)
- dialog_template_utils -> past.builtins (IMPORTS, line 4)
- dialog_template_utils -> constants (IMPORTS, line 5)
- dialog_template_utils -> frameworks.wulf (IMPORTS, line 6)
- dialog_template_utils -> gui.Scaleform.genConsts.CURRENCIES_CONSTANTS (IMPORTS, line 7)
- dialog_template_utils -> gui.impl (IMPORTS, line 8)
- dialog_template_utils -> helpers (IMPORTS, line 9)
- dialog_template_utils -> skeletons.gui.impl (IMPORTS, line 10)
- dialog_template_utils -> gui.impl.pub (IMPORTS, line 12)
- dialog_template_utils -> gui.impl.dialogs.dialog_template (IMPORTS, line 23)

## Function and method calls

- toString -> isinstance (line 15)
- toString -> backport.text (line 16)
- toString -> value (line 16)
- toString -> isinstance (line 17)
- toString -> backport.text (line 18)
- findDialogTemplatesByUniqueID -> dependency.instance (line 24)
- findDialogTemplatesByUniqueID.predicate -> isinstance (line 27)
- findDialogTemplatesByUniqueID -> guiLoader.windowsManager.findViews (line 29)
- checkDialogTemplateIsOpened -> len (line 33)
- checkDialogTemplateIsOpened -> findDialogTemplatesByUniqueID (line 33)
- closeDialogTemplate -> findDialogTemplatesByUniqueID (line 37)
- closeDialogTemplate -> dlg.destroyWindow (line 38)

## Attribute access

- typing.TYPE_CHECKING [LOAD] (line 11)
- backport.text [LOAD] (line 16)
- backport.text [LOAD] (line 18)
- dependency.instance [LOAD] (line 24)
- view.dialogUniqueID [LOAD] (line 27)
- guiLoader.windowsManager.findViews [LOAD] (line 29)
- guiLoader.windowsManager [LOAD] (line 29)
- dlg.destroyWindow [LOAD] (line 38)
- constants.IS_SINGAPORE [LOAD] (line 42)
- CURRENCIES_CONSTANTS.SINGAPORE_ALTERNATIVE_CURRENCIES_SET [LOAD] (line 42)

## Control flow and exception handling

- IF in dialog_template_utils (line 11)
- IF in toString (line 15)
- RETURN in toString (line 16)
- IF in toString (line 17)
- RETURN in toString (line 18)
- RETURN in toString (line 19)
- RETURN in findDialogTemplatesByUniqueID.predicate (line 27)
- RETURN in findDialogTemplatesByUniqueID (line 29)
- RETURN in checkDialogTemplateIsOpened (line 33)
- FOR in closeDialogTemplate (line 37)
- IF in getCurrencyTooltipAlias (line 42)
- RETURN in getCurrencyTooltipAlias (line 43)
- RETURN in getCurrencyTooltipAlias (line 44)

## Name references

- typing in dialog_template_utils (line 11)
- isinstance in toString (line 15)
- value in toString (line 15)
- PyResAccessor in toString (line 15)
- backport in toString (line 16)
- value in toString (line 16)
- isinstance in toString (line 17)
- value in toString (line 17)
- long in toString (line 17)
- int in toString (line 17)
- backport in toString (line 18)
- value in toString (line 18)
- value in toString (line 19)
- dependency in findDialogTemplatesByUniqueID (line 24)
- IGuiLoader in findDialogTemplatesByUniqueID (line 24)
- isinstance in findDialogTemplatesByUniqueID.predicate (line 27)
- view in findDialogTemplatesByUniqueID.predicate (line 27)
- DialogTemplateView in findDialogTemplatesByUniqueID.predicate (line 27)
- view in findDialogTemplatesByUniqueID.predicate (line 27)
- uniqueID in findDialogTemplatesByUniqueID.predicate (line 27)
- guiLoader in findDialogTemplatesByUniqueID (line 29)
- predicate in findDialogTemplatesByUniqueID (line 29)
- len in checkDialogTemplateIsOpened (line 33)
- findDialogTemplatesByUniqueID in checkDialogTemplateIsOpened (line 33)
- uniqueID in checkDialogTemplateIsOpened (line 33)
- findDialogTemplatesByUniqueID in closeDialogTemplate (line 37)
- uniqueID in closeDialogTemplate (line 37)
- dlg in closeDialogTemplate (line 38)
- constants in getCurrencyTooltipAlias (line 42)
- currency in getCurrencyTooltipAlias (line 42)
- CURRENCIES_CONSTANTS in getCurrencyTooltipAlias (line 42)
- currency in getCurrencyTooltipAlias (line 43)
- currency in getCurrencyTooltipAlias (line 44)
