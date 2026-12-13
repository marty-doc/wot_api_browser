# one_time_gift.notification runtime API

- Module: one_time_gift.notification
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:34:55Z
- Symbols: 15
- Resources: 0

## Runtime symbols

### one_time_gift.notification

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
  "attribute_names": [
    "RewardAvailableListener", 
    "absolute_import", 
    "decorators", 
    "listeners", 
    "registerNotificationsListeners", 
    "registerOTGNotificationsListeners"
  ]
}

### one_time_gift.notification.RewardAvailableListener

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 17, 
  "attribute_names": [
    "_RewardAvailableListener__ENTITY_ID", 
    "_RewardAvailableListener__hasNotification", 
    "_RewardAvailableListener__isLoginPopup", 
    "_RewardAvailableListener__isLoginPopupBlocked", 
    "_RewardAvailableListener__isPopUpNotification", 
    "_RewardAvailableListener__isSeniorityAwardsStageCompleted", 
    "_RewardAvailableListener__itemsCache", 
    "_RewardAvailableListener__notifyAsPopup", 
    "_RewardAvailableListener__oneTimeGiftController", 
    "_RewardAvailableListener__tryNotify", 
    "_createDecorator", 
    "_createNotificationData", 
    "start", 
    "stop"
  ], 
  "bases": [
    "notification.listeners.BaseReminderListener"
  ]
}

### one_time_gift.notification.RewardAvailableListener._RewardAvailableListener__hasNotification

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.notification.RewardAvailableListener"
}

### one_time_gift.notification.RewardAvailableListener._RewardAvailableListener__isLoginPopup

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.notification.RewardAvailableListener"
}

### one_time_gift.notification.RewardAvailableListener._RewardAvailableListener__isLoginPopupBlocked

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.notification.RewardAvailableListener"
}

### one_time_gift.notification.RewardAvailableListener._RewardAvailableListener__isPopUpNotification

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.notification.RewardAvailableListener"
}

### one_time_gift.notification.RewardAvailableListener._RewardAvailableListener__isSeniorityAwardsStageCompleted

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.notification.RewardAvailableListener"
}

### one_time_gift.notification.RewardAvailableListener._RewardAvailableListener__notifyAsPopup

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.notification.RewardAvailableListener"
}

### one_time_gift.notification.RewardAvailableListener._RewardAvailableListener__tryNotify

- Kind: method
- Signature: (self, *_, **__)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.notification.RewardAvailableListener"
}

### one_time_gift.notification.RewardAvailableListener._createDecorator

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.notification.RewardAvailableListener"
}

### one_time_gift.notification.RewardAvailableListener._createNotificationData

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.notification.RewardAvailableListener"
}

### one_time_gift.notification.RewardAvailableListener.start

- Kind: method
- Signature: (self, model)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.notification.RewardAvailableListener"
}

### one_time_gift.notification.RewardAvailableListener.stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.notification.RewardAvailableListener"
}

### one_time_gift.notification.registerNotificationsListeners

- Kind: function
- Signature: (listenerClasses)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### one_time_gift.notification.registerOTGNotificationsListeners

- Kind: function
- Signature: ()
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

- one_time_gift.notification.RewardAvailableListener — DECLARES_METHOD → one_time_gift.notification.RewardAvailableListener._RewardAvailableListener__hasNotification (Runtime class dictionary)
- one_time_gift.notification.RewardAvailableListener — DECLARES_METHOD → one_time_gift.notification.RewardAvailableListener._RewardAvailableListener__isLoginPopup (Runtime class dictionary)
- one_time_gift.notification.RewardAvailableListener — DECLARES_METHOD → one_time_gift.notification.RewardAvailableListener._RewardAvailableListener__isLoginPopupBlocked (Runtime class dictionary)
- one_time_gift.notification.RewardAvailableListener — DECLARES_METHOD → one_time_gift.notification.RewardAvailableListener._RewardAvailableListener__isPopUpNotification (Runtime class dictionary)
- one_time_gift.notification.RewardAvailableListener — DECLARES_METHOD → one_time_gift.notification.RewardAvailableListener._RewardAvailableListener__isSeniorityAwardsStageCompleted (Runtime class dictionary)
- one_time_gift.notification.RewardAvailableListener — DECLARES_METHOD → one_time_gift.notification.RewardAvailableListener._RewardAvailableListener__notifyAsPopup (Runtime class dictionary)
- one_time_gift.notification.RewardAvailableListener — DECLARES_METHOD → one_time_gift.notification.RewardAvailableListener._RewardAvailableListener__tryNotify (Runtime class dictionary)
- one_time_gift.notification.RewardAvailableListener — DECLARES_METHOD → one_time_gift.notification.RewardAvailableListener._createDecorator (Runtime class dictionary)
- one_time_gift.notification.RewardAvailableListener — DECLARES_METHOD → one_time_gift.notification.RewardAvailableListener._createNotificationData (Runtime class dictionary)
- one_time_gift.notification.RewardAvailableListener — DECLARES_METHOD → one_time_gift.notification.RewardAvailableListener.start (Runtime class dictionary)
- one_time_gift.notification.RewardAvailableListener — DECLARES_METHOD → one_time_gift.notification.RewardAvailableListener.stop (Runtime class dictionary)
- one_time_gift.notification.RewardAvailableListener — INHERITS → notification.listeners.BaseReminderListener (Runtime class __bases__)
- one_time_gift.notification — IMPORTS → one_time_gift.notification.decorators (Runtime module namespace reference)
- one_time_gift.notification — IMPORTS → one_time_gift.notification.listeners (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:34:55Z | runtime_introspection | Read-only REPL inventory: 15 symbols and 14 relationships.
