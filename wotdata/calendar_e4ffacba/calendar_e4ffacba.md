# calendar runtime API

- Module: calendar
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:15:09Z
- Symbols: 79
- Resources: 0

## Runtime symbols

### calendar

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 58, 
  "attribute_names": [
    "Calendar", 
    "EPOCH", 
    "FRIDAY", 
    "February", 
    "HTMLCalendar", 
    "IllegalMonthError", 
    "IllegalWeekdayError", 
    "January", 
    "LocaleHTMLCalendar", 
    "LocaleTextCalendar", 
    "MONDAY", 
    "SATURDAY", 
    "SUNDAY", 
    "THURSDAY", 
    "TUESDAY", 
    "TextCalendar", 
    "TimeEncoding", 
    "WEDNESDAY", 
    "_EPOCH_ORD", 
    "_colwidth", 
    "_locale", 
    "_localized_day", 
    "_localized_month", 
    "_spacing", 
    "c", 
    "calendar", 
    "datetime", 
    "day_abbr", 
    "day_name", 
    "error", 
    "firstweekday", 
    "format", 
    "formatstring", 
    "isleap", 
    "leapdays", 
    "main", 
    "mdays", 
    "month", 
    "month_abbr", 
    "month_name", 
    "monthcalendar", 
    "monthrange", 
    "prcal", 
    "prmonth", 
    "prweek", 
    "setfirstweekday", 
    "sys", 
    "timegm", 
    "week", 
    "weekday", 
    "weekheader"
  ]
}

### calendar.Calendar

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 18, 
  "attribute_names": [
    "firstweekday", 
    "getfirstweekday", 
    "itermonthdates", 
    "itermonthdays", 
    "itermonthdays2", 
    "iterweekdays", 
    "monthdatescalendar", 
    "monthdays2calendar", 
    "monthdayscalendar", 
    "setfirstweekday", 
    "yeardatescalendar", 
    "yeardays2calendar", 
    "yeardayscalendar"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### calendar.Calendar.firstweekday

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "calendar.Calendar"
}

### calendar.Calendar.getfirstweekday

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "calendar.Calendar"
}

### calendar.Calendar.itermonthdates

- Kind: method
- Signature: (self, year, month)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "calendar.Calendar"
}

### calendar.Calendar.itermonthdays

- Kind: method
- Signature: (self, year, month)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "calendar.Calendar"
}

### calendar.Calendar.itermonthdays2

- Kind: method
- Signature: (self, year, month)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "calendar.Calendar"
}

### calendar.Calendar.iterweekdays

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "calendar.Calendar"
}

### calendar.Calendar.monthdatescalendar

- Kind: method
- Signature: (self, year, month)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "calendar.Calendar"
}

### calendar.Calendar.monthdays2calendar

- Kind: method
- Signature: (self, year, month)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "calendar.Calendar"
}

### calendar.Calendar.monthdayscalendar

- Kind: method
- Signature: (self, year, month)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "calendar.Calendar"
}

### calendar.Calendar.setfirstweekday

- Kind: method
- Signature: (self, firstweekday)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "calendar.Calendar"
}

### calendar.Calendar.yeardatescalendar

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "calendar.Calendar"
}

### calendar.Calendar.yeardays2calendar

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "calendar.Calendar"
}

### calendar.Calendar.yeardayscalendar

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "calendar.Calendar"
}

### calendar.EPOCH

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### calendar.FRIDAY

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### calendar.February

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### calendar.HTMLCalendar

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "cssclasses", 
    "formatday", 
    "formatmonth", 
    "formatmonthname", 
    "formatweek", 
    "formatweekday", 
    "formatweekheader", 
    "formatyear", 
    "formatyearpage"
  ], 
  "bases": [
    "calendar.Calendar"
  ]
}

### calendar.HTMLCalendar.formatday

- Kind: method
- Signature: (self, day, weekday)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "calendar.HTMLCalendar"
}

### calendar.HTMLCalendar.formatmonth

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "calendar.HTMLCalendar"
}

### calendar.HTMLCalendar.formatmonthname

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "calendar.HTMLCalendar"
}

### calendar.HTMLCalendar.formatweek

- Kind: method
- Signature: (self, theweek)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "calendar.HTMLCalendar"
}

### calendar.HTMLCalendar.formatweekday

- Kind: method
- Signature: (self, day)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "calendar.HTMLCalendar"
}

### calendar.HTMLCalendar.formatweekheader

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "calendar.HTMLCalendar"
}

### calendar.HTMLCalendar.formatyear

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "calendar.HTMLCalendar"
}

### calendar.HTMLCalendar.formatyearpage

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "calendar.HTMLCalendar"
}

### calendar.IllegalMonthError

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [], 
  "bases": [
    "exceptions.ValueError"
  ]
}

### calendar.IllegalWeekdayError

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [], 
  "bases": [
    "exceptions.ValueError"
  ]
}

### calendar.January

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### calendar.LocaleHTMLCalendar

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "formatmonthname", 
    "formatweekday"
  ], 
  "bases": [
    "calendar.HTMLCalendar"
  ]
}

### calendar.LocaleHTMLCalendar.formatmonthname

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "calendar.LocaleHTMLCalendar"
}

### calendar.LocaleHTMLCalendar.formatweekday

- Kind: method
- Signature: (self, day)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "calendar.LocaleHTMLCalendar"
}

### calendar.LocaleTextCalendar

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "formatmonthname", 
    "formatweekday"
  ], 
  "bases": [
    "calendar.TextCalendar"
  ]
}

### calendar.LocaleTextCalendar.formatmonthname

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "calendar.LocaleTextCalendar"
}

### calendar.LocaleTextCalendar.formatweekday

- Kind: method
- Signature: (self, day, width)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "calendar.LocaleTextCalendar"
}

### calendar.MONDAY

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### calendar.SATURDAY

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### calendar.SUNDAY

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### calendar.THURSDAY

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### calendar.TUESDAY

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### calendar.TextCalendar

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "formatday", 
    "formatmonth", 
    "formatmonthname", 
    "formatweek", 
    "formatweekday", 
    "formatweekheader", 
    "formatyear", 
    "prmonth", 
    "prweek", 
    "pryear"
  ], 
  "bases": [
    "calendar.Calendar"
  ]
}

### calendar.TextCalendar.formatday

- Kind: method
- Signature: (self, day, weekday, width)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "calendar.TextCalendar"
}

### calendar.TextCalendar.formatmonth

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "calendar.TextCalendar"
}

### calendar.TextCalendar.formatmonthname

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "calendar.TextCalendar"
}

### calendar.TextCalendar.formatweek

- Kind: method
- Signature: (self, theweek, width)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "calendar.TextCalendar"
}

### calendar.TextCalendar.formatweekday

- Kind: method
- Signature: (self, day, width)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "calendar.TextCalendar"
}

### calendar.TextCalendar.formatweekheader

- Kind: method
- Signature: (self, width)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "calendar.TextCalendar"
}

### calendar.TextCalendar.formatyear

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "calendar.TextCalendar"
}

### calendar.TextCalendar.prmonth

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "calendar.TextCalendar"
}

### calendar.TextCalendar.prweek

- Kind: method
- Signature: (self, theweek, width)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "calendar.TextCalendar"
}

### calendar.TextCalendar.pryear

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "calendar.TextCalendar"
}

### calendar.TimeEncoding

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [], 
  "bases": []
}

### calendar.WEDNESDAY

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### calendar._EPOCH_ORD

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### calendar._colwidth

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### calendar._localized_day

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_days", 
    "i"
  ], 
  "bases": []
}

### calendar._localized_month

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_months", 
    "i"
  ], 
  "bases": []
}

### calendar._spacing

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### calendar.c

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    {
      "name": "_firstweekday", 
      "type": "__builtin__.int"
    }
  ], 
  "class": "calendar.TextCalendar"
}

### calendar.calendar

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### calendar.error

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Inappropriate argument value (of correct type).

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [], 
  "bases": [
    "exceptions.StandardError"
  ]
}

### calendar.firstweekday

- Kind: function
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### calendar.format

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### calendar.formatstring

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### calendar.isleap

- Kind: function
- Signature: (year)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### calendar.leapdays

- Kind: function
- Signature: (y1, y2)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### calendar.main

- Kind: function
- Signature: (args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### calendar.month

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### calendar.monthcalendar

- Kind: function
- Signature: (self, year, month)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### calendar.monthrange

- Kind: function
- Signature: (year, month)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### calendar.prcal

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### calendar.prmonth

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### calendar.prweek

- Kind: function
- Signature: (self, theweek, width)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### calendar.setfirstweekday

- Kind: function
- Signature: (firstweekday)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### calendar.timegm

- Kind: function
- Signature: (tuple)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### calendar.week

- Kind: function
- Signature: (self, theweek, width)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### calendar.weekday

- Kind: function
- Signature: (year, month, day)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### calendar.weekheader

- Kind: function
- Signature: (self, width)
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

- calendar.Calendar — DECLARES_METHOD → calendar.Calendar.getfirstweekday (Runtime class dictionary)
- calendar.Calendar — DECLARES_METHOD → calendar.Calendar.itermonthdates (Runtime class dictionary)
- calendar.Calendar — DECLARES_METHOD → calendar.Calendar.itermonthdays (Runtime class dictionary)
- calendar.Calendar — DECLARES_METHOD → calendar.Calendar.itermonthdays2 (Runtime class dictionary)
- calendar.Calendar — DECLARES_METHOD → calendar.Calendar.iterweekdays (Runtime class dictionary)
- calendar.Calendar — DECLARES_METHOD → calendar.Calendar.monthdatescalendar (Runtime class dictionary)
- calendar.Calendar — DECLARES_METHOD → calendar.Calendar.monthdays2calendar (Runtime class dictionary)
- calendar.Calendar — DECLARES_METHOD → calendar.Calendar.monthdayscalendar (Runtime class dictionary)
- calendar.Calendar — DECLARES_METHOD → calendar.Calendar.setfirstweekday (Runtime class dictionary)
- calendar.Calendar — DECLARES_METHOD → calendar.Calendar.yeardatescalendar (Runtime class dictionary)
- calendar.Calendar — DECLARES_METHOD → calendar.Calendar.yeardays2calendar (Runtime class dictionary)
- calendar.Calendar — DECLARES_METHOD → calendar.Calendar.yeardayscalendar (Runtime class dictionary)
- calendar.Calendar — DECLARES_PROPERTY → calendar.Calendar.firstweekday (Runtime property descriptor)
- calendar.Calendar — INHERITS → __builtin__.object (Runtime class __bases__)
- calendar.HTMLCalendar — DECLARES_METHOD → calendar.HTMLCalendar.formatday (Runtime class dictionary)
- calendar.HTMLCalendar — DECLARES_METHOD → calendar.HTMLCalendar.formatmonth (Runtime class dictionary)
- calendar.HTMLCalendar — DECLARES_METHOD → calendar.HTMLCalendar.formatmonthname (Runtime class dictionary)
- calendar.HTMLCalendar — DECLARES_METHOD → calendar.HTMLCalendar.formatweek (Runtime class dictionary)
- calendar.HTMLCalendar — DECLARES_METHOD → calendar.HTMLCalendar.formatweekday (Runtime class dictionary)
- calendar.HTMLCalendar — DECLARES_METHOD → calendar.HTMLCalendar.formatweekheader (Runtime class dictionary)
- calendar.HTMLCalendar — DECLARES_METHOD → calendar.HTMLCalendar.formatyear (Runtime class dictionary)
- calendar.HTMLCalendar — DECLARES_METHOD → calendar.HTMLCalendar.formatyearpage (Runtime class dictionary)
- calendar.HTMLCalendar — INHERITS → calendar.Calendar (Runtime class __bases__)
- calendar.IllegalMonthError — INHERITS → exceptions.ValueError (Runtime class __bases__)
- calendar.IllegalWeekdayError — INHERITS → exceptions.ValueError (Runtime class __bases__)
- calendar.LocaleHTMLCalendar — DECLARES_METHOD → calendar.LocaleHTMLCalendar.formatmonthname (Runtime class dictionary)
- calendar.LocaleHTMLCalendar — DECLARES_METHOD → calendar.LocaleHTMLCalendar.formatweekday (Runtime class dictionary)
- calendar.LocaleHTMLCalendar — INHERITS → calendar.HTMLCalendar (Runtime class __bases__)
- calendar.LocaleTextCalendar — DECLARES_METHOD → calendar.LocaleTextCalendar.formatmonthname (Runtime class dictionary)
- calendar.LocaleTextCalendar — DECLARES_METHOD → calendar.LocaleTextCalendar.formatweekday (Runtime class dictionary)
- calendar.LocaleTextCalendar — INHERITS → calendar.TextCalendar (Runtime class __bases__)
- calendar.TextCalendar — DECLARES_METHOD → calendar.TextCalendar.formatday (Runtime class dictionary)
- calendar.TextCalendar — DECLARES_METHOD → calendar.TextCalendar.formatmonth (Runtime class dictionary)
- calendar.TextCalendar — DECLARES_METHOD → calendar.TextCalendar.formatmonthname (Runtime class dictionary)
- calendar.TextCalendar — DECLARES_METHOD → calendar.TextCalendar.formatweek (Runtime class dictionary)
- calendar.TextCalendar — DECLARES_METHOD → calendar.TextCalendar.formatweekday (Runtime class dictionary)
- calendar.TextCalendar — DECLARES_METHOD → calendar.TextCalendar.formatweekheader (Runtime class dictionary)
- calendar.TextCalendar — DECLARES_METHOD → calendar.TextCalendar.formatyear (Runtime class dictionary)
- calendar.TextCalendar — DECLARES_METHOD → calendar.TextCalendar.prmonth (Runtime class dictionary)
- calendar.TextCalendar — DECLARES_METHOD → calendar.TextCalendar.prweek (Runtime class dictionary)
- calendar.TextCalendar — DECLARES_METHOD → calendar.TextCalendar.pryear (Runtime class dictionary)
- calendar.TextCalendar — INHERITS → calendar.Calendar (Runtime class __bases__)
- calendar.error — INHERITS → exceptions.StandardError (Runtime class __bases__)
- calendar — EXPOSES_RUNTIME_INSTANCE → calendar.TextCalendar (Instance found in module global namespace)
- calendar — IMPORTS → datetime (Runtime module namespace reference)
- calendar — IMPORTS → locale (Runtime module namespace reference)
- calendar — IMPORTS → sys (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-12T22:38:21Z | runtime_introspection | Read-only REPL inventory: 79 symbols and 47 relationships.
