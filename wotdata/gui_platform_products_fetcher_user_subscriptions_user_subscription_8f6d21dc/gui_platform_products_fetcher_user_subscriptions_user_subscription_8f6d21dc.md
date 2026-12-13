# gui.platform.products_fetcher.user_subscriptions.user_subscription runtime API

- Module: gui.platform.products_fetcher.user_subscriptions.user_subscription
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:25:38Z
- Symbols: 11
- Resources: 0

## Runtime symbols

### gui.platform.products_fetcher.user_subscriptions.user_subscription

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 17, 
  "attribute_names": [
    "BILLING_PERIOD_DAYS_MAP", 
    "Dict", 
    "Enum", 
    "SUBSCRIPTION_CANCEL_STATUSES", 
    "SubscriptionRequestPlatform", 
    "SubscriptionStatus", 
    "UserSubscription", 
    "WotPlusPeriodicityEnum", 
    "_logger", 
    "getTimestampFromISO", 
    "logging"
  ]
}

### gui.platform.products_fetcher.user_subscriptions.user_subscription.Dict

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 20, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_generic_negative_cache", 
    "_abc_generic_negative_cache_version", 
    "_abc_registry", 
    "_gorg"
  ], 
  "bases": [
    "__builtin__.dict", 
    "typing.MutableMapping"
  ]
}

### gui.platform.products_fetcher.user_subscriptions.user_subscription.Enum

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Generic enumeration.

    Derive from this class to define new enumerations.



Attributes JSON:
{
  "attribute_count": 23, 
  "attribute_names": [
    "_convert", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_", 
    "name", 
    "value"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.platform.products_fetcher.user_subscriptions.user_subscription.Enum._convert

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.products_fetcher.user_subscriptions.user_subscription.Enum"
}

### gui.platform.products_fetcher.user_subscriptions.user_subscription.SubscriptionRequestPlatform

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "STEAM", 
    "UNKNOWN", 
    "WG_PLATFORM", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### gui.platform.products_fetcher.user_subscriptions.user_subscription.SubscriptionStatus

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 17, 
  "attribute_names": [
    "ACTIVE", 
    "GDPR_SUSPENDED", 
    "INACTIVE", 
    "NEW", 
    "NEXT_PAYMENT_UNAVAILABLE", 
    "WAITING_FOR_PURCHASE", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### gui.platform.products_fetcher.user_subscriptions.user_subscription.UserSubscription

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "billingPeriod", 
    "loadFromData", 
    "nextBillingTime", 
    "platform", 
    "productCode", 
    "status", 
    "subscriptionId"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.platform.products_fetcher.user_subscriptions.user_subscription.UserSubscription.loadFromData

- Kind: method
- Signature: (self, subscriptionData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.products_fetcher.user_subscriptions.user_subscription.UserSubscription"
}

### gui.platform.products_fetcher.user_subscriptions.user_subscription.WotPlusPeriodicityEnum

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 20, 
  "attribute_names": [
    "P12MONTHS", 
    "P6MONTHS", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.IntEnum"
  ]
}

### gui.platform.products_fetcher.user_subscriptions.user_subscription._logger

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

### gui.platform.products_fetcher.user_subscriptions.user_subscription.getTimestampFromISO

- Kind: function
- Signature: (timeISO)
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

- gui.platform.products_fetcher.user_subscriptions.user_subscription.Dict — INHERITS → __builtin__.dict (Runtime class __bases__)
- gui.platform.products_fetcher.user_subscriptions.user_subscription.Dict — INHERITS → typing.MutableMapping (Runtime class __bases__)
- gui.platform.products_fetcher.user_subscriptions.user_subscription.Enum — DECLARES_METHOD → gui.platform.products_fetcher.user_subscriptions.user_subscription.Enum._convert (Runtime class dictionary)
- gui.platform.products_fetcher.user_subscriptions.user_subscription.Enum — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.platform.products_fetcher.user_subscriptions.user_subscription.SubscriptionRequestPlatform — INHERITS → enum.Enum (Runtime class __bases__)
- gui.platform.products_fetcher.user_subscriptions.user_subscription.SubscriptionStatus — INHERITS → enum.Enum (Runtime class __bases__)
- gui.platform.products_fetcher.user_subscriptions.user_subscription.UserSubscription — DECLARES_METHOD → gui.platform.products_fetcher.user_subscriptions.user_subscription.UserSubscription.loadFromData (Runtime class dictionary)
- gui.platform.products_fetcher.user_subscriptions.user_subscription.UserSubscription — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.platform.products_fetcher.user_subscriptions.user_subscription.WotPlusPeriodicityEnum — INHERITS → enum.IntEnum (Runtime class __bases__)
- gui.platform.products_fetcher.user_subscriptions.user_subscription — EXPOSES_RUNTIME_INSTANCE → BWLogging.BWLogger (Instance found in module global namespace)
- gui.platform.products_fetcher.user_subscriptions.user_subscription — IMPORTS → logging (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:25:38Z | runtime_introspection | Read-only REPL inventory: 11 symbols and 11 relationships.
