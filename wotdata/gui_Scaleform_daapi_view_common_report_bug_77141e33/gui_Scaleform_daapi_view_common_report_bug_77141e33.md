# gui.Scaleform.daapi.view.common.report_bug runtime API

- Module: gui.Scaleform.daapi.view.common.report_bug
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:26:33Z
- Symbols: 17
- Resources: 0

## Runtime symbols

### gui.Scaleform.daapi.view.common.report_bug

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 18, 
  "attribute_names": [
    "DIALOG_BUTTON_ID", 
    "DialogsInterface", 
    "GUI_SETTINGS", 
    "IExternalLinksController", 
    "R", 
    "ReportBugPanel", 
    "ReportBugPanelMeta", 
    "absolute_import", 
    "adisp_process", 
    "backport", 
    "dependency", 
    "makeHtmlString"
  ]
}

### gui.Scaleform.daapi.view.common.report_bug.DIALOG_BUTTON_ID

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "CLOSE", 
    "HYPERLINK", 
    "SUBMIT"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.common.report_bug.GUI_SETTINGS

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    {
      "name": "_GuiSettings__settings", 
      "type": "__builtin__.dict"
    }
  ], 
  "class": "gui.GuiSettings.GuiSettings"
}

### gui.Scaleform.daapi.view.common.report_bug.IExternalLinksController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "externalAllowed", 
    "getURL", 
    "open"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

### gui.Scaleform.daapi.view.common.report_bug.IExternalLinksController.externalAllowed

- Kind: method
- Signature: (self, url)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.common.report_bug.IExternalLinksController"
}

### gui.Scaleform.daapi.view.common.report_bug.IExternalLinksController.getURL

- Kind: method
- Signature: (self, name, params, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.common.report_bug.IExternalLinksController"
}

### gui.Scaleform.daapi.view.common.report_bug.IExternalLinksController.open

- Kind: method
- Signature: (self, url)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.common.report_bug.IExternalLinksController"
}

### gui.Scaleform.daapi.view.common.report_bug.ReportBugPanel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_populate", 
    "makeHyperLink", 
    "reportBug", 
    "reportBugOpenConfirm"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.meta.ReportBugPanelMeta.ReportBugPanelMeta"
  ]
}

### gui.Scaleform.daapi.view.common.report_bug.ReportBugPanel._populate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.common.report_bug.ReportBugPanel"
}

### gui.Scaleform.daapi.view.common.report_bug.ReportBugPanel.makeHyperLink

- Kind: method
- Signature: (linkType, text)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.common.report_bug.ReportBugPanel"
}

### gui.Scaleform.daapi.view.common.report_bug.ReportBugPanel.reportBug

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.common.report_bug.ReportBugPanel"
}

### gui.Scaleform.daapi.view.common.report_bug.ReportBugPanel.reportBugOpenConfirm

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.common.report_bug.ReportBugPanel"
}

### gui.Scaleform.daapi.view.common.report_bug.ReportBugPanelMeta

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "as_setHyperLinkS", 
    "reportBug"
  ], 
  "bases": [
    "gui.Scaleform.framework.entities.BaseDAAPIComponent.BaseDAAPIComponent"
  ]
}

### gui.Scaleform.daapi.view.common.report_bug.ReportBugPanelMeta.as_setHyperLinkS

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.common.report_bug.ReportBugPanelMeta"
}

### gui.Scaleform.daapi.view.common.report_bug.ReportBugPanelMeta.reportBug

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.common.report_bug.ReportBugPanelMeta"
}

### gui.Scaleform.daapi.view.common.report_bug.adisp_process

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.Scaleform.daapi.view.common.report_bug.makeHtmlString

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

- gui.Scaleform.daapi.view.common.report_bug.DIALOG_BUTTON_ID — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.common.report_bug.IExternalLinksController — DECLARES_METHOD → gui.Scaleform.daapi.view.common.report_bug.IExternalLinksController.externalAllowed (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.report_bug.IExternalLinksController — DECLARES_METHOD → gui.Scaleform.daapi.view.common.report_bug.IExternalLinksController.getURL (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.report_bug.IExternalLinksController — DECLARES_METHOD → gui.Scaleform.daapi.view.common.report_bug.IExternalLinksController.open (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.report_bug.IExternalLinksController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.Scaleform.daapi.view.common.report_bug.ReportBugPanelMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.common.report_bug.ReportBugPanelMeta.as_setHyperLinkS (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.report_bug.ReportBugPanelMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.common.report_bug.ReportBugPanelMeta.reportBug (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.report_bug.ReportBugPanelMeta — INHERITS → gui.Scaleform.framework.entities.BaseDAAPIComponent.BaseDAAPIComponent (Runtime class __bases__)
- gui.Scaleform.daapi.view.common.report_bug.ReportBugPanel — DECLARES_METHOD → gui.Scaleform.daapi.view.common.report_bug.ReportBugPanel._populate (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.report_bug.ReportBugPanel — DECLARES_METHOD → gui.Scaleform.daapi.view.common.report_bug.ReportBugPanel.makeHyperLink (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.report_bug.ReportBugPanel — DECLARES_METHOD → gui.Scaleform.daapi.view.common.report_bug.ReportBugPanel.reportBug (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.report_bug.ReportBugPanel — DECLARES_METHOD → gui.Scaleform.daapi.view.common.report_bug.ReportBugPanel.reportBugOpenConfirm (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.report_bug.ReportBugPanel — INHERITS → gui.Scaleform.daapi.view.meta.ReportBugPanelMeta.ReportBugPanelMeta (Runtime class __bases__)
- gui.Scaleform.daapi.view.common.report_bug — EXPOSES_RUNTIME_INSTANCE → gui.GuiSettings.GuiSettings (Instance found in module global namespace)
- gui.Scaleform.daapi.view.common.report_bug — IMPORTS → gui.DialogsInterface (Runtime module namespace reference)
- gui.Scaleform.daapi.view.common.report_bug — IMPORTS → gui.impl.backport (Runtime module namespace reference)
- gui.Scaleform.daapi.view.common.report_bug — IMPORTS → helpers.dependency (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:26:33Z | runtime_introspection | Read-only REPL inventory: 17 symbols and 17 relationships.
