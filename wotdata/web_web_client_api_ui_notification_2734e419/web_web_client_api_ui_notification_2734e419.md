# web.web_client_api.ui.notification runtime API

- Module: web.web_client_api.ui.notification
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:38:23Z
- Symbols: 17
- Resources: 0

## Runtime symbols

### web.web_client_api.ui.notification

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 18, 
  "attribute_names": [
    "Field", 
    "NotificationWebApiMixin", 
    "SM_TYPE", 
    "W2CSchema", 
    "WebCommandException", 
    "_NotificationSchema", 
    "absolute_import", 
    "basestring", 
    "pushI18nMessage", 
    "pushMessage", 
    "viewitems", 
    "w2c"
  ]
}

### web.web_client_api.ui.notification.Field

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "default", 
    "deprecated", 
    "hasType", 
    "hasValidator", 
    "required", 
    "type", 
    "validator"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### web.web_client_api.ui.notification.Field.hasType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.ui.notification.Field"
}

### web.web_client_api.ui.notification.Field.hasValidator

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.ui.notification.Field"
}

### web.web_client_api.ui.notification.NotificationWebApiMixin

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "notification"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### web.web_client_api.ui.notification.NotificationWebApiMixin.notification

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.ui.notification.NotificationWebApiMixin"
}

### web.web_client_api.ui.notification.W2CSchema

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_W2CSchemaMeta__methods", 
    "_W2CSchemaMeta__schema"
  ], 
  "bases": [
    "web.web_client_api.Schema"
  ]
}

### web.web_client_api.ui.notification.WebCommandException

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [], 
  "bases": [
    "soft_exception.SoftException"
  ]
}

### web.web_client_api.ui.notification._NotificationSchema

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "_W2CSchemaMeta__methods", 
    "_W2CSchemaMeta__schema", 
    "hasI18nKey", 
    "hasKey", 
    "hasMessage", 
    "i18n_data", 
    "i18n_key", 
    "key", 
    "message", 
    "message_data", 
    "type"
  ], 
  "bases": [
    "web.web_client_api.W2CSchema"
  ]
}

### web.web_client_api.ui.notification._NotificationSchema.hasI18nKey

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.ui.notification._NotificationSchema"
}

### web.web_client_api.ui.notification._NotificationSchema.hasKey

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.ui.notification._NotificationSchema"
}

### web.web_client_api.ui.notification._NotificationSchema.hasMessage

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.ui.notification._NotificationSchema"
}

### web.web_client_api.ui.notification.basestring

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Type basestring cannot be instantiated; it is the base for str and unicode.

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [], 
  "bases": [
    "__builtin__.object"
  ]
}

### web.web_client_api.ui.notification.pushI18nMessage

- Kind: function
- Signature: (key, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### web.web_client_api.ui.notification.pushMessage

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### web.web_client_api.ui.notification.viewitems

- Kind: function
- Signature: (obj, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### web.web_client_api.ui.notification.w2c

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

- web.web_client_api.ui.notification.Field — DECLARES_METHOD → web.web_client_api.ui.notification.Field.hasType (Runtime class dictionary)
- web.web_client_api.ui.notification.Field — DECLARES_METHOD → web.web_client_api.ui.notification.Field.hasValidator (Runtime class dictionary)
- web.web_client_api.ui.notification.Field — INHERITS → __builtin__.object (Runtime class __bases__)
- web.web_client_api.ui.notification.NotificationWebApiMixin — DECLARES_METHOD → web.web_client_api.ui.notification.NotificationWebApiMixin.notification (Runtime class dictionary)
- web.web_client_api.ui.notification.NotificationWebApiMixin — INHERITS → __builtin__.object (Runtime class __bases__)
- web.web_client_api.ui.notification.W2CSchema — INHERITS → web.web_client_api.Schema (Runtime class __bases__)
- web.web_client_api.ui.notification.WebCommandException — INHERITS → soft_exception.SoftException (Runtime class __bases__)
- web.web_client_api.ui.notification._NotificationSchema — DECLARES_METHOD → web.web_client_api.ui.notification._NotificationSchema.hasI18nKey (Runtime class dictionary)
- web.web_client_api.ui.notification._NotificationSchema — DECLARES_METHOD → web.web_client_api.ui.notification._NotificationSchema.hasKey (Runtime class dictionary)
- web.web_client_api.ui.notification._NotificationSchema — DECLARES_METHOD → web.web_client_api.ui.notification._NotificationSchema.hasMessage (Runtime class dictionary)
- web.web_client_api.ui.notification._NotificationSchema — INHERITS → web.web_client_api.W2CSchema (Runtime class __bases__)
- web.web_client_api.ui.notification.basestring — INHERITS → __builtin__.object (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:38:23Z | runtime_introspection | Read-only REPL inventory: 17 symbols and 12 relationships.
