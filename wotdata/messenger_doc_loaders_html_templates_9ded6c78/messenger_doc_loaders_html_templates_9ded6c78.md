# messenger.doc_loaders.html_templates runtime API

- Module: messenger.doc_loaders.html_templates
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T13:04:53Z
- Symbols: 20
- Resources: 0

## Runtime symbols

### messenger.doc_loaders.html_templates

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "LOG_WARNING", 
    "MessageTemplates", 
    "NotificationGroup", 
    "NotificationPriorityLevel", 
    "_MessageTemplate", 
    "absolute_import", 
    "html_translation", 
    "loadForMessage", 
    "loadForOthers", 
    "templates", 
    "viewitems"
  ]
}

### messenger.doc_loaders.html_templates.LOG_WARNING

- Kind: function
- Signature: (msg, *kargs, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "msg"
    ], 
    "code_flags": 81999, 
    "defaults": [], 
    "filename": "scripts/common/debug_utils.py", 
    "first_line": 269, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### messenger.doc_loaders.html_templates.MessageTemplates

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_make", 
    "_makeBgIconsData", 
    "_makeButtonData", 
    "format", 
    "groupID", 
    "lifeTime", 
    "priority"
  ], 
  "bases": [
    "helpers.html.templates.XMLCollection"
  ]
}

### messenger.doc_loaders.html_templates.MessageTemplates._make

- Kind: method
- Signature: (self, source)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.doc_loaders.html_templates.MessageTemplates", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "source"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/doc_loaders/html_templates.py", 
    "first_line": 81, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.doc_loaders.html_templates.MessageTemplates._makeBgIconsData

- Kind: method
- Signature: (self, section)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.doc_loaders.html_templates.MessageTemplates", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "section"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/doc_loaders/html_templates.py", 
    "first_line": 199, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.doc_loaders.html_templates.MessageTemplates._makeButtonData

- Kind: method
- Signature: (self, sourceID, section)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.doc_loaders.html_templates.MessageTemplates", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "sourceID", 
      "section"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/doc_loaders/html_templates.py", 
    "first_line": 155, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.doc_loaders.html_templates.MessageTemplates.format

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.doc_loaders.html_templates.MessageTemplates", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "key", 
      "ctx"
    ], 
    "code_flags": 16459, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/messenger/doc_loaders/html_templates.py", 
    "first_line": 48, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

### messenger.doc_loaders.html_templates.MessageTemplates.groupID

- Kind: method
- Signature: (self, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.doc_loaders.html_templates.MessageTemplates", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "key"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/doc_loaders/html_templates.py", 
    "first_line": 69, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.doc_loaders.html_templates.MessageTemplates.lifeTime

- Kind: method
- Signature: (self, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.doc_loaders.html_templates.MessageTemplates", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "key"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/doc_loaders/html_templates.py", 
    "first_line": 72, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.doc_loaders.html_templates.MessageTemplates.priority

- Kind: method
- Signature: (self, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.doc_loaders.html_templates.MessageTemplates", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "key"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/doc_loaders/html_templates.py", 
    "first_line": 66, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.doc_loaders.html_templates.NotificationGroup

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "ALL", 
    "INFO", 
    "INVITE", 
    "OFFER"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### messenger.doc_loaders.html_templates.NotificationPriorityLevel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "HIGH", 
    "LOW", 
    "MEDIUM", 
    "NC_MAPPING", 
    "RANGE", 
    "convertFromNC"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### messenger.doc_loaders.html_templates.NotificationPriorityLevel.convertFromNC

- Kind: method
- Signature: (cls, priority)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.doc_loaders.html_templates.NotificationPriorityLevel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "priority"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/notifications.py", 
    "first_line": 23, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.doc_loaders.html_templates._MessageTemplate

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "format", 
    "lifeTime"
  ], 
  "bases": [
    "helpers.html.templates.Template"
  ]
}

### messenger.doc_loaders.html_templates._MessageTemplate.format

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.doc_loaders.html_templates._MessageTemplate", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "ctx", 
      "data"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "scripts/client/messenger/doc_loaders/html_templates.py", 
    "first_line": 21, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.doc_loaders.html_templates._MessageTemplate.lifeTime

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger.doc_loaders.html_templates._MessageTemplate"
}

### messenger.doc_loaders.html_templates.html_translation

- Kind: function
- Signature: (text)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "text"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/html/__init__.py", 
    "first_line": 32, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.doc_loaders.html_templates.loadForMessage

- Kind: function
- Signature: (_, section, settings)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "_", 
      "section", 
      "settings"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/doc_loaders/html_templates.py", 
    "first_line": 216, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.doc_loaders.html_templates.loadForOthers

- Kind: function
- Signature: (_, section, settings)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "_", 
      "section", 
      "settings"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/doc_loaders/html_templates.py", 
    "first_line": 220, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.doc_loaders.html_templates.viewitems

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

- messenger.doc_loaders.html_templates.MessageTemplates — DECLARES_METHOD → messenger.doc_loaders.html_templates.MessageTemplates._make (Runtime class dictionary)
- messenger.doc_loaders.html_templates.MessageTemplates — DECLARES_METHOD → messenger.doc_loaders.html_templates.MessageTemplates._makeBgIconsData (Runtime class dictionary)
- messenger.doc_loaders.html_templates.MessageTemplates — DECLARES_METHOD → messenger.doc_loaders.html_templates.MessageTemplates._makeButtonData (Runtime class dictionary)
- messenger.doc_loaders.html_templates.MessageTemplates — DECLARES_METHOD → messenger.doc_loaders.html_templates.MessageTemplates.format (Runtime class dictionary)
- messenger.doc_loaders.html_templates.MessageTemplates — DECLARES_METHOD → messenger.doc_loaders.html_templates.MessageTemplates.groupID (Runtime class dictionary)
- messenger.doc_loaders.html_templates.MessageTemplates — DECLARES_METHOD → messenger.doc_loaders.html_templates.MessageTemplates.lifeTime (Runtime class dictionary)
- messenger.doc_loaders.html_templates.MessageTemplates — DECLARES_METHOD → messenger.doc_loaders.html_templates.MessageTemplates.priority (Runtime class dictionary)
- messenger.doc_loaders.html_templates.MessageTemplates — INHERITS → helpers.html.templates.XMLCollection (Runtime class __bases__)
- messenger.doc_loaders.html_templates.NotificationGroup — INHERITS → __builtin__.object (Runtime class __bases__)
- messenger.doc_loaders.html_templates.NotificationPriorityLevel — DECLARES_METHOD → messenger.doc_loaders.html_templates.NotificationPriorityLevel.convertFromNC (Runtime class dictionary)
- messenger.doc_loaders.html_templates.NotificationPriorityLevel — INHERITS → __builtin__.object (Runtime class __bases__)
- messenger.doc_loaders.html_templates._MessageTemplate — DECLARES_METHOD → messenger.doc_loaders.html_templates._MessageTemplate.format (Runtime class dictionary)
- messenger.doc_loaders.html_templates._MessageTemplate — DECLARES_PROPERTY → messenger.doc_loaders.html_templates._MessageTemplate.lifeTime (Runtime property descriptor)
- messenger.doc_loaders.html_templates._MessageTemplate — INHERITS → helpers.html.templates.Template (Runtime class __bases__)
- messenger.doc_loaders.html_templates — IMPORTS → helpers.html.templates (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T13:04:53Z | runtime_introspection | Read-only REPL inventory: 20 symbols and 15 relationships.
