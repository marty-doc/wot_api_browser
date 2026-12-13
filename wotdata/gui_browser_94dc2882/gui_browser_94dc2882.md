# gui.browser runtime API

- Module: gui.browser
- Status: runtime_inspected
- Last researched (UTC): 2026-12-12T22:44:29Z
- Symbols: 20
- Resources: 0

## Runtime symbols

### gui.browser

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
  "attribute_names": [
    "BrowserViewWebHandlers", 
    "WebCommandHandler", 
    "WebEventSender", 
    "_logger", 
    "absolute_import", 
    "logging", 
    "typing"
  ]
}

### gui.browser.BrowserViewWebHandlers

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "_BrowserViewWebHandlers__browser", 
    "_BrowserViewWebHandlers__onWebCommandCallback", 
    "_BrowserViewWebHandlers__onWebEventCallback", 
    "_BrowserViewWebHandlers__webCommandHandler", 
    "_BrowserViewWebHandlers__webEventSender", 
    "fini", 
    "handleCommand"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.browser.BrowserViewWebHandlers._BrowserViewWebHandlers__onWebCommandCallback

- Kind: method
- Signature: (self, callbackData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.browser.BrowserViewWebHandlers"
}

### gui.browser.BrowserViewWebHandlers._BrowserViewWebHandlers__onWebEventCallback

- Kind: method
- Signature: (self, callbackData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.browser.BrowserViewWebHandlers"
}

### gui.browser.BrowserViewWebHandlers.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.browser.BrowserViewWebHandlers"
}

### gui.browser.BrowserViewWebHandlers.handleCommand

- Kind: method
- Signature: (self, command)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.browser.BrowserViewWebHandlers"
}

### gui.browser.WebCommandHandler

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "_WebCommandHandler__createCtx", 
    "addHandler", 
    "addHandlers", 
    "fini", 
    "handleCommand", 
    "handleWebCommand", 
    "removeHandler"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.browser.WebCommandHandler._WebCommandHandler__createCtx

- Kind: method
- Signature: (self, commandName, webId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.browser.WebCommandHandler"
}

### gui.browser.WebCommandHandler.addHandler

- Kind: method
- Signature: (self, handler)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.browser.WebCommandHandler"
}

### gui.browser.WebCommandHandler.addHandlers

- Kind: method
- Signature: (self, handlers)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.browser.WebCommandHandler"
}

### gui.browser.WebCommandHandler.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.browser.WebCommandHandler"
}

### gui.browser.WebCommandHandler.handleCommand

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.browser.WebCommandHandler"
}

### gui.browser.WebCommandHandler.handleWebCommand

- Kind: method
- Signature: (self, webCommand)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.browser.WebCommandHandler"
}

### gui.browser.WebCommandHandler.removeHandler

- Kind: method
- Signature: (self, handler)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.browser.WebCommandHandler"
}

### gui.browser.WebEventSender

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "_createHandlers", 
    "fini", 
    "init", 
    "sendEvent"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.browser.WebEventSender._createHandlers

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.browser.WebEventSender"
}

### gui.browser.WebEventSender.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.browser.WebEventSender"
}

### gui.browser.WebEventSender.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.browser.WebEventSender"
}

### gui.browser.WebEventSender.sendEvent

- Kind: method
- Signature: (self, webEvent)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.browser.WebEventSender"
}

### gui.browser._logger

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

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- gui.browser.BrowserViewWebHandlers — DECLARES_METHOD → gui.browser.BrowserViewWebHandlers._BrowserViewWebHandlers__onWebCommandCallback (Runtime class dictionary)
- gui.browser.BrowserViewWebHandlers — DECLARES_METHOD → gui.browser.BrowserViewWebHandlers._BrowserViewWebHandlers__onWebEventCallback (Runtime class dictionary)
- gui.browser.BrowserViewWebHandlers — DECLARES_METHOD → gui.browser.BrowserViewWebHandlers.fini (Runtime class dictionary)
- gui.browser.BrowserViewWebHandlers — DECLARES_METHOD → gui.browser.BrowserViewWebHandlers.handleCommand (Runtime class dictionary)
- gui.browser.BrowserViewWebHandlers — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.browser.WebCommandHandler — DECLARES_METHOD → gui.browser.WebCommandHandler._WebCommandHandler__createCtx (Runtime class dictionary)
- gui.browser.WebCommandHandler — DECLARES_METHOD → gui.browser.WebCommandHandler.addHandler (Runtime class dictionary)
- gui.browser.WebCommandHandler — DECLARES_METHOD → gui.browser.WebCommandHandler.addHandlers (Runtime class dictionary)
- gui.browser.WebCommandHandler — DECLARES_METHOD → gui.browser.WebCommandHandler.fini (Runtime class dictionary)
- gui.browser.WebCommandHandler — DECLARES_METHOD → gui.browser.WebCommandHandler.handleCommand (Runtime class dictionary)
- gui.browser.WebCommandHandler — DECLARES_METHOD → gui.browser.WebCommandHandler.handleWebCommand (Runtime class dictionary)
- gui.browser.WebCommandHandler — DECLARES_METHOD → gui.browser.WebCommandHandler.removeHandler (Runtime class dictionary)
- gui.browser.WebCommandHandler — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.browser.WebEventSender — DECLARES_METHOD → gui.browser.WebEventSender._createHandlers (Runtime class dictionary)
- gui.browser.WebEventSender — DECLARES_METHOD → gui.browser.WebEventSender.fini (Runtime class dictionary)
- gui.browser.WebEventSender — DECLARES_METHOD → gui.browser.WebEventSender.init (Runtime class dictionary)
- gui.browser.WebEventSender — DECLARES_METHOD → gui.browser.WebEventSender.sendEvent (Runtime class dictionary)
- gui.browser.WebEventSender — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.browser — EXPOSES_RUNTIME_INSTANCE → BWLogging.BWLogger (Instance found in module global namespace)
- gui.browser — IMPORTS → logging (Runtime module namespace reference)
- gui.browser — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-12T22:44:29Z | runtime_introspection | Read-only REPL inventory: 20 symbols and 21 relationships.
