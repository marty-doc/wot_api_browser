# gui.game_control.links_handlers.ExternalLinksHandler runtime API

- Module: gui.game_control.links_handlers.ExternalLinksHandler
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:08:36Z
- Symbols: 72
- Resources: 0

## Runtime symbols

### gui.game_control.links_handlers.ExternalLinksHandler

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 17, 
  "attribute_names": [
    "ExternalLinksHandler", 
    "GUI_SETTINGS", 
    "IExternalLinksController", 
    "ILoginManager", 
    "OpenLinkEvent", 
    "URLMacros", 
    "_LISTENERS", 
    "_logger", 
    "absolute_import", 
    "adisp_async", 
    "adisp_process", 
    "dependency", 
    "external", 
    "g_eventBus", 
    "logging", 
    "typing", 
    "viewitems"
  ]
}

### gui.game_control.links_handlers.ExternalLinksHandler.ExternalLinksHandler

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 33, 
  "attribute_names": [
    "_ExternalLinksHandler__loginManager", 
    "_ExternalLinksHandler__openParsedUrl", 
    "_getHandlers", 
    "_handleClanCreate", 
    "_handleClanRulesURL", 
    "_handleClanSearch", 
    "_handleFortDescription", 
    "_handleFrontlineChangesURL", 
    "_handleGmCapURL", 
    "_handleGmPromoSummaryURL", 
    "_handleGmPromoURL", 
    "_handleGmSummaryURL", 
    "_handleInvitesManagementURL", 
    "_handleMigrationURL", 
    "_handleOpenBundleStepsURL", 
    "_handleOpenPaymentURL", 
    "_handleOpenPremShopURL", 
    "_handleOpenRecoveryPasswordURL", 
    "_handleOpenRegistrationURL", 
    "_handleParsedURL", 
    "_handleReportContentURL", 
    "_handleSecuritySettingsURL", 
    "_handleSpecifiedURL", 
    "_handleSteamSubscriptionManagementURL", 
    "_handleSupportURL", 
    "_handleTokenShopURL", 
    "_handleWotPlusShopURL", 
    "_handleWotPlusSteamShopURL", 
    "externalAllowed", 
    "fini", 
    "getURL", 
    "init", 
    "open"
  ], 
  "bases": [
    "skeletons.gui.game_control.IExternalLinksController"
  ]
}

### gui.game_control.links_handlers.ExternalLinksHandler.ExternalLinksHandler._ExternalLinksHandler__openParsedUrl

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.links_handlers.ExternalLinksHandler.ExternalLinksHandler", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/client_common/adisp.py", 
    "first_line": 173, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.game_control.links_handlers.ExternalLinksHandler.ExternalLinksHandler._getHandlers

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.links_handlers.ExternalLinksHandler.ExternalLinksHandler", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/links_handlers/ExternalLinksHandler.py", 
    "first_line": 226, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.links_handlers.ExternalLinksHandler.ExternalLinksHandler._handleClanCreate

- Kind: method
- Signature: (self, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.links_handlers.ExternalLinksHandler.ExternalLinksHandler", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "_"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/links_handlers/ExternalLinksHandler.py", 
    "first_line": 184, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.links_handlers.ExternalLinksHandler.ExternalLinksHandler._handleClanRulesURL

- Kind: method
- Signature: (self, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.links_handlers.ExternalLinksHandler.ExternalLinksHandler", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "_"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/links_handlers/ExternalLinksHandler.py", 
    "first_line": 169, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.links_handlers.ExternalLinksHandler.ExternalLinksHandler._handleClanSearch

- Kind: method
- Signature: (self, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.links_handlers.ExternalLinksHandler.ExternalLinksHandler", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "_"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/links_handlers/ExternalLinksHandler.py", 
    "first_line": 181, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.links_handlers.ExternalLinksHandler.ExternalLinksHandler._handleFortDescription

- Kind: method
- Signature: (self, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.links_handlers.ExternalLinksHandler.ExternalLinksHandler", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "_"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/links_handlers/ExternalLinksHandler.py", 
    "first_line": 178, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.links_handlers.ExternalLinksHandler.ExternalLinksHandler._handleFrontlineChangesURL

- Kind: method
- Signature: (self, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.links_handlers.ExternalLinksHandler.ExternalLinksHandler", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "_"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/links_handlers/ExternalLinksHandler.py", 
    "first_line": 205, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.links_handlers.ExternalLinksHandler.ExternalLinksHandler._handleGmCapURL

- Kind: method
- Signature: (self, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.links_handlers.ExternalLinksHandler.ExternalLinksHandler", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "_"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/links_handlers/ExternalLinksHandler.py", 
    "first_line": 196, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.links_handlers.ExternalLinksHandler.ExternalLinksHandler._handleGmPromoSummaryURL

- Kind: method
- Signature: (self, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.links_handlers.ExternalLinksHandler.ExternalLinksHandler", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "_"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/links_handlers/ExternalLinksHandler.py", 
    "first_line": 193, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.links_handlers.ExternalLinksHandler.ExternalLinksHandler._handleGmPromoURL

- Kind: method
- Signature: (self, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.links_handlers.ExternalLinksHandler.ExternalLinksHandler", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "_"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/links_handlers/ExternalLinksHandler.py", 
    "first_line": 199, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.links_handlers.ExternalLinksHandler.ExternalLinksHandler._handleGmSummaryURL

- Kind: method
- Signature: (self, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.links_handlers.ExternalLinksHandler.ExternalLinksHandler", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "_"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/links_handlers/ExternalLinksHandler.py", 
    "first_line": 190, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.links_handlers.ExternalLinksHandler.ExternalLinksHandler._handleInvitesManagementURL

- Kind: method
- Signature: (self, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.links_handlers.ExternalLinksHandler.ExternalLinksHandler", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "_"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/links_handlers/ExternalLinksHandler.py", 
    "first_line": 187, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.links_handlers.ExternalLinksHandler.ExternalLinksHandler._handleMigrationURL

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.links_handlers.ExternalLinksHandler.ExternalLinksHandler", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/links_handlers/ExternalLinksHandler.py", 
    "first_line": 175, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.links_handlers.ExternalLinksHandler.ExternalLinksHandler._handleOpenBundleStepsURL

- Kind: method
- Signature: (self, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.links_handlers.ExternalLinksHandler.ExternalLinksHandler", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "_"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/links_handlers/ExternalLinksHandler.py", 
    "first_line": 223, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.links_handlers.ExternalLinksHandler.ExternalLinksHandler._handleOpenPaymentURL

- Kind: method
- Signature: (self, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.links_handlers.ExternalLinksHandler.ExternalLinksHandler", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "_"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/links_handlers/ExternalLinksHandler.py", 
    "first_line": 163, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.links_handlers.ExternalLinksHandler.ExternalLinksHandler._handleOpenPremShopURL

- Kind: method
- Signature: (self, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.links_handlers.ExternalLinksHandler.ExternalLinksHandler", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "_"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/links_handlers/ExternalLinksHandler.py", 
    "first_line": 202, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.links_handlers.ExternalLinksHandler.ExternalLinksHandler._handleOpenRecoveryPasswordURL

- Kind: method
- Signature: (self, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.links_handlers.ExternalLinksHandler.ExternalLinksHandler", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "_"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/links_handlers/ExternalLinksHandler.py", 
    "first_line": 160, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.links_handlers.ExternalLinksHandler.ExternalLinksHandler._handleOpenRegistrationURL

- Kind: method
- Signature: (self, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.links_handlers.ExternalLinksHandler.ExternalLinksHandler", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "_"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/links_handlers/ExternalLinksHandler.py", 
    "first_line": 157, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.links_handlers.ExternalLinksHandler.ExternalLinksHandler._handleParsedURL

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.links_handlers.ExternalLinksHandler.ExternalLinksHandler", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/links_handlers/ExternalLinksHandler.py", 
    "first_line": 154, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.links_handlers.ExternalLinksHandler.ExternalLinksHandler._handleReportContentURL

- Kind: method
- Signature: (self, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.links_handlers.ExternalLinksHandler.ExternalLinksHandler", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "_"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/links_handlers/ExternalLinksHandler.py", 
    "first_line": 220, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.links_handlers.ExternalLinksHandler.ExternalLinksHandler._handleSecuritySettingsURL

- Kind: method
- Signature: (self, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.links_handlers.ExternalLinksHandler.ExternalLinksHandler", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "_"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/links_handlers/ExternalLinksHandler.py", 
    "first_line": 166, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.links_handlers.ExternalLinksHandler.ExternalLinksHandler._handleSpecifiedURL

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.links_handlers.ExternalLinksHandler.ExternalLinksHandler", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/links_handlers/ExternalLinksHandler.py", 
    "first_line": 146, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.links_handlers.ExternalLinksHandler.ExternalLinksHandler._handleSteamSubscriptionManagementURL

- Kind: method
- Signature: (self, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.links_handlers.ExternalLinksHandler.ExternalLinksHandler", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "_"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/links_handlers/ExternalLinksHandler.py", 
    "first_line": 217, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.links_handlers.ExternalLinksHandler.ExternalLinksHandler._handleSupportURL

- Kind: method
- Signature: (self, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.links_handlers.ExternalLinksHandler.ExternalLinksHandler", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "_"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/links_handlers/ExternalLinksHandler.py", 
    "first_line": 172, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.links_handlers.ExternalLinksHandler.ExternalLinksHandler._handleTokenShopURL

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.links_handlers.ExternalLinksHandler.ExternalLinksHandler", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/links_handlers/ExternalLinksHandler.py", 
    "first_line": 208, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.links_handlers.ExternalLinksHandler.ExternalLinksHandler._handleWotPlusShopURL

- Kind: method
- Signature: (self, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.links_handlers.ExternalLinksHandler.ExternalLinksHandler", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "_"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/links_handlers/ExternalLinksHandler.py", 
    "first_line": 214, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.links_handlers.ExternalLinksHandler.ExternalLinksHandler._handleWotPlusSteamShopURL

- Kind: method
- Signature: (self, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.links_handlers.ExternalLinksHandler.ExternalLinksHandler", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "_"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/links_handlers/ExternalLinksHandler.py", 
    "first_line": 211, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.links_handlers.ExternalLinksHandler.ExternalLinksHandler.externalAllowed

- Kind: method
- Signature: (self, url)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.links_handlers.ExternalLinksHandler.ExternalLinksHandler", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "url"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/links_handlers/ExternalLinksHandler.py", 
    "first_line": 138, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.links_handlers.ExternalLinksHandler.ExternalLinksHandler.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.links_handlers.ExternalLinksHandler.ExternalLinksHandler", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/links_handlers/ExternalLinksHandler.py", 
    "first_line": 88, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.links_handlers.ExternalLinksHandler.ExternalLinksHandler.getURL

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.links_handlers.ExternalLinksHandler.ExternalLinksHandler", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/client_common/adisp.py", 
    "first_line": 189, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.game_control.links_handlers.ExternalLinksHandler.ExternalLinksHandler.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.links_handlers.ExternalLinksHandler.ExternalLinksHandler", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/links_handlers/ExternalLinksHandler.py", 
    "first_line": 68, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.links_handlers.ExternalLinksHandler.ExternalLinksHandler.open

- Kind: method
- Signature: (self, url)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.links_handlers.ExternalLinksHandler.ExternalLinksHandler", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "url"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/links_handlers/ExternalLinksHandler.py", 
    "first_line": 106, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.links_handlers.ExternalLinksHandler.GUI_SETTINGS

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

### gui.game_control.links_handlers.ExternalLinksHandler.IExternalLinksController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "externalAllowed", 
    "getURL", 
    "open"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

### gui.game_control.links_handlers.ExternalLinksHandler.IExternalLinksController.externalAllowed

- Kind: method
- Signature: (self, url)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.links_handlers.ExternalLinksHandler.IExternalLinksController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "url"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 577, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.links_handlers.ExternalLinksHandler.IExternalLinksController.getURL

- Kind: method
- Signature: (self, name, params, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.links_handlers.ExternalLinksHandler.IExternalLinksController", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "name", 
      "params", 
      "callback"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 573, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.links_handlers.ExternalLinksHandler.IExternalLinksController.open

- Kind: method
- Signature: (self, url)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.links_handlers.ExternalLinksHandler.IExternalLinksController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "url"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 569, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.links_handlers.ExternalLinksHandler.ILoginManager

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 23, 
  "attribute_names": [
    "addOnWgcErrorListener", 
    "checkWgcCouldRetry", 
    "clearPreferences", 
    "clearToken2Preference", 
    "fini", 
    "getAvailableSocialNetworks", 
    "getPreference", 
    "getWgcPublication", 
    "init", 
    "initiateLogin", 
    "initiateRelogin", 
    "initiateSocialLogin", 
    "isWgcSteam", 
    "onConnectionInitiated", 
    "onConnectionRejected", 
    "removeOnWgcErrorListener", 
    "servers", 
    "stopWgc", 
    "tryPrepareWGCLogin", 
    "tryWgcLogin", 
    "wgcAvailable", 
    "writePeripheryLifetime", 
    "writePreferences"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.game_control.links_handlers.ExternalLinksHandler.ILoginManager.addOnWgcErrorListener

- Kind: method
- Signature: (self, listener)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.links_handlers.ExternalLinksHandler.ILoginManager", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "listener"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/login_manager.py", 
    "first_line": 37, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.links_handlers.ExternalLinksHandler.ILoginManager.checkWgcCouldRetry

- Kind: method
- Signature: (self, loginStatus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.links_handlers.ExternalLinksHandler.ILoginManager", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "loginStatus"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/login_manager.py", 
    "first_line": 34, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.links_handlers.ExternalLinksHandler.ILoginManager.clearPreferences

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.links_handlers.ExternalLinksHandler.ILoginManager", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/login_manager.py", 
    "first_line": 68, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.links_handlers.ExternalLinksHandler.ILoginManager.clearToken2Preference

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.links_handlers.ExternalLinksHandler.ILoginManager", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/login_manager.py", 
    "first_line": 71, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.links_handlers.ExternalLinksHandler.ILoginManager.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.links_handlers.ExternalLinksHandler.ILoginManager", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/login_manager.py", 
    "first_line": 46, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.links_handlers.ExternalLinksHandler.ILoginManager.getAvailableSocialNetworks

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.links_handlers.ExternalLinksHandler.ILoginManager", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/login_manager.py", 
    "first_line": 80, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.links_handlers.ExternalLinksHandler.ILoginManager.getPreference

- Kind: method
- Signature: (self, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.links_handlers.ExternalLinksHandler.ILoginManager", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "key"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/login_manager.py", 
    "first_line": 65, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.links_handlers.ExternalLinksHandler.ILoginManager.getWgcPublication

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.links_handlers.ExternalLinksHandler.ILoginManager", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/login_manager.py", 
    "first_line": 22, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.links_handlers.ExternalLinksHandler.ILoginManager.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.links_handlers.ExternalLinksHandler.ILoginManager", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/login_manager.py", 
    "first_line": 43, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.links_handlers.ExternalLinksHandler.ILoginManager.initiateLogin

- Kind: method
- Signature: (self, email, password, serverName, isSocialToken2Login, rememberUser)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.links_handlers.ExternalLinksHandler.ILoginManager", 
  "signature_details": {
    "arg_count": 6, 
    "argument_names": [
      "self", 
      "email", 
      "password", 
      "serverName", 
      "isSocialToken2Login", 
      "rememberUser"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/login_manager.py", 
    "first_line": 49, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.links_handlers.ExternalLinksHandler.ILoginManager.initiateRelogin

- Kind: method
- Signature: (self, login, token2, serverName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.links_handlers.ExternalLinksHandler.ILoginManager", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "login", 
      "token2", 
      "serverName"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/login_manager.py", 
    "first_line": 62, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.links_handlers.ExternalLinksHandler.ILoginManager.initiateSocialLogin

- Kind: method
- Signature: (self, socialNetworkName, serverName, rememberUser, isRegistration)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.links_handlers.ExternalLinksHandler.ILoginManager", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "socialNetworkName", 
      "serverName", 
      "rememberUser", 
      "isRegistration"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/login_manager.py", 
    "first_line": 52, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.links_handlers.ExternalLinksHandler.ILoginManager.isWgcSteam

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.links_handlers.ExternalLinksHandler.ILoginManager"
}

### gui.game_control.links_handlers.ExternalLinksHandler.ILoginManager.removeOnWgcErrorListener

- Kind: method
- Signature: (self, listener)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.links_handlers.ExternalLinksHandler.ILoginManager", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "listener"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/login_manager.py", 
    "first_line": 40, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.links_handlers.ExternalLinksHandler.ILoginManager.servers

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.links_handlers.ExternalLinksHandler.ILoginManager"
}

### gui.game_control.links_handlers.ExternalLinksHandler.ILoginManager.stopWgc

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.links_handlers.ExternalLinksHandler.ILoginManager", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/login_manager.py", 
    "first_line": 59, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.links_handlers.ExternalLinksHandler.ILoginManager.tryPrepareWGCLogin

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.links_handlers.ExternalLinksHandler.ILoginManager", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/login_manager.py", 
    "first_line": 31, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.links_handlers.ExternalLinksHandler.ILoginManager.tryWgcLogin

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.links_handlers.ExternalLinksHandler.ILoginManager", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "serverName"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/login_manager.py", 
    "first_line": 56, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.links_handlers.ExternalLinksHandler.ILoginManager.wgcAvailable

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.links_handlers.ExternalLinksHandler.ILoginManager"
}

### gui.game_control.links_handlers.ExternalLinksHandler.ILoginManager.writePeripheryLifetime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.links_handlers.ExternalLinksHandler.ILoginManager", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/login_manager.py", 
    "first_line": 77, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.links_handlers.ExternalLinksHandler.ILoginManager.writePreferences

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.links_handlers.ExternalLinksHandler.ILoginManager", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/login_manager.py", 
    "first_line": 74, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.links_handlers.ExternalLinksHandler.OpenLinkEvent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 28, 
  "attribute_names": [
    "CLAN_CREATE", 
    "CLAN_RULES", 
    "CLAN_SEARCH", 
    "FIRE_EXTINGUISHERHELP_HELP", 
    "FORT_DESC", 
    "FRONTLINE_CHANGES", 
    "GLOBAL_MAP_CAP", 
    "GLOBAL_MAP_PROMO", 
    "GLOBAL_MAP_PROMO_SUMMARY", 
    "GLOBAL_MAP_SUMMARY", 
    "INVIETES_MANAGEMENT", 
    "MEDKIT_HELP", 
    "MIGRATION", 
    "OPEN_BUNDLE_STEPS", 
    "PARSED", 
    "PAYMENT", 
    "PREM_SHOP", 
    "RECOVERY_PASSWORD", 
    "REGISTRATION", 
    "REPAIRKITHELP_HELP", 
    "REPORT_CONTENT", 
    "SECURITY_SETTINGS", 
    "SPECIFIED", 
    "STEAM_SUBSCRIPTION_MANAGEMENT", 
    "SUPPORT", 
    "TOKEN_SHOP", 
    "WOT_PLUS_SHOP", 
    "WOT_PLUS_STEAM_SHOP"
  ], 
  "bases": [
    "gui.shared.event_bus.SharedEvent"
  ]
}

### gui.game_control.links_handlers.ExternalLinksHandler.URLMacros

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_URLMacros__MACROS_PREFIX", 
    "_getUserMacrosName", 
    "_replace", 
    "clear", 
    "hasMarcos", 
    "parse"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.game_control.links_handlers.ExternalLinksHandler.URLMacros._getUserMacrosName

- Kind: method
- Signature: (self, macros)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.links_handlers.ExternalLinksHandler.URLMacros", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "macros"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/links.py", 
    "first_line": 82, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.links_handlers.ExternalLinksHandler.URLMacros._replace

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.links_handlers.ExternalLinksHandler.URLMacros", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/client_common/adisp.py", 
    "first_line": 189, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.game_control.links_handlers.ExternalLinksHandler.URLMacros.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.links_handlers.ExternalLinksHandler.URLMacros", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/links.py", 
    "first_line": 40, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.links_handlers.ExternalLinksHandler.URLMacros.hasMarcos

- Kind: method
- Signature: (self, url)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.links_handlers.ExternalLinksHandler.URLMacros", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "url"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/links.py", 
    "first_line": 46, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.links_handlers.ExternalLinksHandler.URLMacros.parse

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.links_handlers.ExternalLinksHandler.URLMacros", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/client_common/adisp.py", 
    "first_line": 189, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.game_control.links_handlers.ExternalLinksHandler._logger

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    {
      "name": "disabled", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "manager", 
      "type": "logging.Manager"
    }, 
    {
      "name": "propagate", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "name", 
      "type": "__builtin__.str"
    }, 
    {
      "name": "filters", 
      "type": "__builtin__.list"
    }, 
    {
      "name": "handlers", 
      "type": "__builtin__.list"
    }, 
    {
      "name": "parent", 
      "type": "BWLogging.BWLogger"
    }, 
    {
      "name": "level", 
      "type": "__builtin__.int"
    }
  ], 
  "class": "BWLogging.BWLogger"
}

### gui.game_control.links_handlers.ExternalLinksHandler.adisp_async

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "func", 
      "cbname", 
      "cbwrapper"
    ], 
    "code_flags": 16387, 
    "defaults": [
      "callback", 
      "<default:__builtin__.function>"
    ], 
    "filename": "scripts/client_common/adisp.py", 
    "first_line": 188, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.links_handlers.ExternalLinksHandler.adisp_process

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "func", 
      "stepCallback"
    ], 
    "code_flags": 16387, 
    "defaults": [
      "<default:__builtin__.function>"
    ], 
    "filename": "scripts/client_common/adisp.py", 
    "first_line": 171, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.links_handlers.ExternalLinksHandler.viewitems

- Kind: function
- Signature: (obj, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "obj"
    ], 
    "code_flags": 75, 
    "defaults": [], 
    "filename": "scripts/common/site-packages/future-1.0.0/future/utils/__init__.py", 
    "first_line": 272, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- gui.game_control.links_handlers.ExternalLinksHandler.ExternalLinksHandler — DECLARES_METHOD → gui.game_control.links_handlers.ExternalLinksHandler.ExternalLinksHandler._ExternalLinksHandler__openParsedUrl (Runtime class dictionary)
- gui.game_control.links_handlers.ExternalLinksHandler.ExternalLinksHandler — DECLARES_METHOD → gui.game_control.links_handlers.ExternalLinksHandler.ExternalLinksHandler._getHandlers (Runtime class dictionary)
- gui.game_control.links_handlers.ExternalLinksHandler.ExternalLinksHandler — DECLARES_METHOD → gui.game_control.links_handlers.ExternalLinksHandler.ExternalLinksHandler._handleClanCreate (Runtime class dictionary)
- gui.game_control.links_handlers.ExternalLinksHandler.ExternalLinksHandler — DECLARES_METHOD → gui.game_control.links_handlers.ExternalLinksHandler.ExternalLinksHandler._handleClanRulesURL (Runtime class dictionary)
- gui.game_control.links_handlers.ExternalLinksHandler.ExternalLinksHandler — DECLARES_METHOD → gui.game_control.links_handlers.ExternalLinksHandler.ExternalLinksHandler._handleClanSearch (Runtime class dictionary)
- gui.game_control.links_handlers.ExternalLinksHandler.ExternalLinksHandler — DECLARES_METHOD → gui.game_control.links_handlers.ExternalLinksHandler.ExternalLinksHandler._handleFortDescription (Runtime class dictionary)
- gui.game_control.links_handlers.ExternalLinksHandler.ExternalLinksHandler — DECLARES_METHOD → gui.game_control.links_handlers.ExternalLinksHandler.ExternalLinksHandler._handleFrontlineChangesURL (Runtime class dictionary)
- gui.game_control.links_handlers.ExternalLinksHandler.ExternalLinksHandler — DECLARES_METHOD → gui.game_control.links_handlers.ExternalLinksHandler.ExternalLinksHandler._handleGmCapURL (Runtime class dictionary)
- gui.game_control.links_handlers.ExternalLinksHandler.ExternalLinksHandler — DECLARES_METHOD → gui.game_control.links_handlers.ExternalLinksHandler.ExternalLinksHandler._handleGmPromoSummaryURL (Runtime class dictionary)
- gui.game_control.links_handlers.ExternalLinksHandler.ExternalLinksHandler — DECLARES_METHOD → gui.game_control.links_handlers.ExternalLinksHandler.ExternalLinksHandler._handleGmPromoURL (Runtime class dictionary)
- gui.game_control.links_handlers.ExternalLinksHandler.ExternalLinksHandler — DECLARES_METHOD → gui.game_control.links_handlers.ExternalLinksHandler.ExternalLinksHandler._handleGmSummaryURL (Runtime class dictionary)
- gui.game_control.links_handlers.ExternalLinksHandler.ExternalLinksHandler — DECLARES_METHOD → gui.game_control.links_handlers.ExternalLinksHandler.ExternalLinksHandler._handleInvitesManagementURL (Runtime class dictionary)
- gui.game_control.links_handlers.ExternalLinksHandler.ExternalLinksHandler — DECLARES_METHOD → gui.game_control.links_handlers.ExternalLinksHandler.ExternalLinksHandler._handleMigrationURL (Runtime class dictionary)
- gui.game_control.links_handlers.ExternalLinksHandler.ExternalLinksHandler — DECLARES_METHOD → gui.game_control.links_handlers.ExternalLinksHandler.ExternalLinksHandler._handleOpenBundleStepsURL (Runtime class dictionary)
- gui.game_control.links_handlers.ExternalLinksHandler.ExternalLinksHandler — DECLARES_METHOD → gui.game_control.links_handlers.ExternalLinksHandler.ExternalLinksHandler._handleOpenPaymentURL (Runtime class dictionary)
- gui.game_control.links_handlers.ExternalLinksHandler.ExternalLinksHandler — DECLARES_METHOD → gui.game_control.links_handlers.ExternalLinksHandler.ExternalLinksHandler._handleOpenPremShopURL (Runtime class dictionary)
- gui.game_control.links_handlers.ExternalLinksHandler.ExternalLinksHandler — DECLARES_METHOD → gui.game_control.links_handlers.ExternalLinksHandler.ExternalLinksHandler._handleOpenRecoveryPasswordURL (Runtime class dictionary)
- gui.game_control.links_handlers.ExternalLinksHandler.ExternalLinksHandler — DECLARES_METHOD → gui.game_control.links_handlers.ExternalLinksHandler.ExternalLinksHandler._handleOpenRegistrationURL (Runtime class dictionary)
- gui.game_control.links_handlers.ExternalLinksHandler.ExternalLinksHandler — DECLARES_METHOD → gui.game_control.links_handlers.ExternalLinksHandler.ExternalLinksHandler._handleParsedURL (Runtime class dictionary)
- gui.game_control.links_handlers.ExternalLinksHandler.ExternalLinksHandler — DECLARES_METHOD → gui.game_control.links_handlers.ExternalLinksHandler.ExternalLinksHandler._handleReportContentURL (Runtime class dictionary)
- gui.game_control.links_handlers.ExternalLinksHandler.ExternalLinksHandler — DECLARES_METHOD → gui.game_control.links_handlers.ExternalLinksHandler.ExternalLinksHandler._handleSecuritySettingsURL (Runtime class dictionary)
- gui.game_control.links_handlers.ExternalLinksHandler.ExternalLinksHandler — DECLARES_METHOD → gui.game_control.links_handlers.ExternalLinksHandler.ExternalLinksHandler._handleSpecifiedURL (Runtime class dictionary)
- gui.game_control.links_handlers.ExternalLinksHandler.ExternalLinksHandler — DECLARES_METHOD → gui.game_control.links_handlers.ExternalLinksHandler.ExternalLinksHandler._handleSteamSubscriptionManagementURL (Runtime class dictionary)
- gui.game_control.links_handlers.ExternalLinksHandler.ExternalLinksHandler — DECLARES_METHOD → gui.game_control.links_handlers.ExternalLinksHandler.ExternalLinksHandler._handleSupportURL (Runtime class dictionary)
- gui.game_control.links_handlers.ExternalLinksHandler.ExternalLinksHandler — DECLARES_METHOD → gui.game_control.links_handlers.ExternalLinksHandler.ExternalLinksHandler._handleTokenShopURL (Runtime class dictionary)
- gui.game_control.links_handlers.ExternalLinksHandler.ExternalLinksHandler — DECLARES_METHOD → gui.game_control.links_handlers.ExternalLinksHandler.ExternalLinksHandler._handleWotPlusShopURL (Runtime class dictionary)
- gui.game_control.links_handlers.ExternalLinksHandler.ExternalLinksHandler — DECLARES_METHOD → gui.game_control.links_handlers.ExternalLinksHandler.ExternalLinksHandler._handleWotPlusSteamShopURL (Runtime class dictionary)
- gui.game_control.links_handlers.ExternalLinksHandler.ExternalLinksHandler — DECLARES_METHOD → gui.game_control.links_handlers.ExternalLinksHandler.ExternalLinksHandler.externalAllowed (Runtime class dictionary)
- gui.game_control.links_handlers.ExternalLinksHandler.ExternalLinksHandler — DECLARES_METHOD → gui.game_control.links_handlers.ExternalLinksHandler.ExternalLinksHandler.fini (Runtime class dictionary)
- gui.game_control.links_handlers.ExternalLinksHandler.ExternalLinksHandler — DECLARES_METHOD → gui.game_control.links_handlers.ExternalLinksHandler.ExternalLinksHandler.getURL (Runtime class dictionary)
- gui.game_control.links_handlers.ExternalLinksHandler.ExternalLinksHandler — DECLARES_METHOD → gui.game_control.links_handlers.ExternalLinksHandler.ExternalLinksHandler.init (Runtime class dictionary)
- gui.game_control.links_handlers.ExternalLinksHandler.ExternalLinksHandler — DECLARES_METHOD → gui.game_control.links_handlers.ExternalLinksHandler.ExternalLinksHandler.open (Runtime class dictionary)
- gui.game_control.links_handlers.ExternalLinksHandler.ExternalLinksHandler — INHERITS → skeletons.gui.game_control.IExternalLinksController (Runtime class __bases__)
- gui.game_control.links_handlers.ExternalLinksHandler.IExternalLinksController — DECLARES_METHOD → gui.game_control.links_handlers.ExternalLinksHandler.IExternalLinksController.externalAllowed (Runtime class dictionary)
- gui.game_control.links_handlers.ExternalLinksHandler.IExternalLinksController — DECLARES_METHOD → gui.game_control.links_handlers.ExternalLinksHandler.IExternalLinksController.getURL (Runtime class dictionary)
- gui.game_control.links_handlers.ExternalLinksHandler.IExternalLinksController — DECLARES_METHOD → gui.game_control.links_handlers.ExternalLinksHandler.IExternalLinksController.open (Runtime class dictionary)
- gui.game_control.links_handlers.ExternalLinksHandler.IExternalLinksController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.game_control.links_handlers.ExternalLinksHandler.ILoginManager — DECLARES_METHOD → gui.game_control.links_handlers.ExternalLinksHandler.ILoginManager.addOnWgcErrorListener (Runtime class dictionary)
- gui.game_control.links_handlers.ExternalLinksHandler.ILoginManager — DECLARES_METHOD → gui.game_control.links_handlers.ExternalLinksHandler.ILoginManager.checkWgcCouldRetry (Runtime class dictionary)
- gui.game_control.links_handlers.ExternalLinksHandler.ILoginManager — DECLARES_METHOD → gui.game_control.links_handlers.ExternalLinksHandler.ILoginManager.clearPreferences (Runtime class dictionary)
- gui.game_control.links_handlers.ExternalLinksHandler.ILoginManager — DECLARES_METHOD → gui.game_control.links_handlers.ExternalLinksHandler.ILoginManager.clearToken2Preference (Runtime class dictionary)
- gui.game_control.links_handlers.ExternalLinksHandler.ILoginManager — DECLARES_METHOD → gui.game_control.links_handlers.ExternalLinksHandler.ILoginManager.fini (Runtime class dictionary)
- gui.game_control.links_handlers.ExternalLinksHandler.ILoginManager — DECLARES_METHOD → gui.game_control.links_handlers.ExternalLinksHandler.ILoginManager.getAvailableSocialNetworks (Runtime class dictionary)
- gui.game_control.links_handlers.ExternalLinksHandler.ILoginManager — DECLARES_METHOD → gui.game_control.links_handlers.ExternalLinksHandler.ILoginManager.getPreference (Runtime class dictionary)
- gui.game_control.links_handlers.ExternalLinksHandler.ILoginManager — DECLARES_METHOD → gui.game_control.links_handlers.ExternalLinksHandler.ILoginManager.getWgcPublication (Runtime class dictionary)
- gui.game_control.links_handlers.ExternalLinksHandler.ILoginManager — DECLARES_METHOD → gui.game_control.links_handlers.ExternalLinksHandler.ILoginManager.init (Runtime class dictionary)
- gui.game_control.links_handlers.ExternalLinksHandler.ILoginManager — DECLARES_METHOD → gui.game_control.links_handlers.ExternalLinksHandler.ILoginManager.initiateLogin (Runtime class dictionary)
- gui.game_control.links_handlers.ExternalLinksHandler.ILoginManager — DECLARES_METHOD → gui.game_control.links_handlers.ExternalLinksHandler.ILoginManager.initiateRelogin (Runtime class dictionary)
- gui.game_control.links_handlers.ExternalLinksHandler.ILoginManager — DECLARES_METHOD → gui.game_control.links_handlers.ExternalLinksHandler.ILoginManager.initiateSocialLogin (Runtime class dictionary)
- gui.game_control.links_handlers.ExternalLinksHandler.ILoginManager — DECLARES_METHOD → gui.game_control.links_handlers.ExternalLinksHandler.ILoginManager.removeOnWgcErrorListener (Runtime class dictionary)
- gui.game_control.links_handlers.ExternalLinksHandler.ILoginManager — DECLARES_METHOD → gui.game_control.links_handlers.ExternalLinksHandler.ILoginManager.stopWgc (Runtime class dictionary)
- gui.game_control.links_handlers.ExternalLinksHandler.ILoginManager — DECLARES_METHOD → gui.game_control.links_handlers.ExternalLinksHandler.ILoginManager.tryPrepareWGCLogin (Runtime class dictionary)
- gui.game_control.links_handlers.ExternalLinksHandler.ILoginManager — DECLARES_METHOD → gui.game_control.links_handlers.ExternalLinksHandler.ILoginManager.tryWgcLogin (Runtime class dictionary)
- gui.game_control.links_handlers.ExternalLinksHandler.ILoginManager — DECLARES_METHOD → gui.game_control.links_handlers.ExternalLinksHandler.ILoginManager.writePeripheryLifetime (Runtime class dictionary)
- gui.game_control.links_handlers.ExternalLinksHandler.ILoginManager — DECLARES_METHOD → gui.game_control.links_handlers.ExternalLinksHandler.ILoginManager.writePreferences (Runtime class dictionary)
- gui.game_control.links_handlers.ExternalLinksHandler.ILoginManager — DECLARES_PROPERTY → gui.game_control.links_handlers.ExternalLinksHandler.ILoginManager.isWgcSteam (Runtime property descriptor)
- gui.game_control.links_handlers.ExternalLinksHandler.ILoginManager — DECLARES_PROPERTY → gui.game_control.links_handlers.ExternalLinksHandler.ILoginManager.servers (Runtime property descriptor)
- gui.game_control.links_handlers.ExternalLinksHandler.ILoginManager — DECLARES_PROPERTY → gui.game_control.links_handlers.ExternalLinksHandler.ILoginManager.wgcAvailable (Runtime property descriptor)
- gui.game_control.links_handlers.ExternalLinksHandler.ILoginManager — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.game_control.links_handlers.ExternalLinksHandler.OpenLinkEvent — INHERITS → gui.shared.event_bus.SharedEvent (Runtime class __bases__)
- gui.game_control.links_handlers.ExternalLinksHandler.URLMacros — DECLARES_METHOD → gui.game_control.links_handlers.ExternalLinksHandler.URLMacros._getUserMacrosName (Runtime class dictionary)
- gui.game_control.links_handlers.ExternalLinksHandler.URLMacros — DECLARES_METHOD → gui.game_control.links_handlers.ExternalLinksHandler.URLMacros._replace (Runtime class dictionary)
- gui.game_control.links_handlers.ExternalLinksHandler.URLMacros — DECLARES_METHOD → gui.game_control.links_handlers.ExternalLinksHandler.URLMacros.clear (Runtime class dictionary)
- gui.game_control.links_handlers.ExternalLinksHandler.URLMacros — DECLARES_METHOD → gui.game_control.links_handlers.ExternalLinksHandler.URLMacros.hasMarcos (Runtime class dictionary)
- gui.game_control.links_handlers.ExternalLinksHandler.URLMacros — DECLARES_METHOD → gui.game_control.links_handlers.ExternalLinksHandler.URLMacros.parse (Runtime class dictionary)
- gui.game_control.links_handlers.ExternalLinksHandler.URLMacros — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.game_control.links_handlers.ExternalLinksHandler — EXPOSES_RUNTIME_INSTANCE → BWLogging.BWLogger (Instance found in module global namespace)
- gui.game_control.links_handlers.ExternalLinksHandler — EXPOSES_RUNTIME_INSTANCE → gui.GuiSettings.GuiSettings (Instance found in module global namespace)
- gui.game_control.links_handlers.ExternalLinksHandler — IMPORTS → gui.game_control.links_handlers.external (Runtime module namespace reference)
- gui.game_control.links_handlers.ExternalLinksHandler — IMPORTS → helpers.dependency (Runtime module namespace reference)
- gui.game_control.links_handlers.ExternalLinksHandler — IMPORTS → logging (Runtime module namespace reference)
- gui.game_control.links_handlers.ExternalLinksHandler — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:08:36Z | runtime_introspection | Read-only REPL inventory: 72 symbols and 72 relationships.
