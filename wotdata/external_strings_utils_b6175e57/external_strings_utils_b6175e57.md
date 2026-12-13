# external_strings_utils runtime API

- Module: external_strings_utils
- Status: runtime_inspected
- Last researched (UTC): 2026-12-12T22:40:28Z
- Symbols: 53
- Resources: 0

## Runtime symbols

### external_strings_utils

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 65, 
  "attribute_names": [
    "CLAN_DESCR_MAX_BYTES", 
    "CLAN_DESCR_MAX_LENGTH", 
    "CLAN_MOTTO_MAX_BYTES", 
    "CLAN_MOTTO_MAX_LENGTH", 
    "CREDENTIALS_RESTRICTION", 
    "CREDENTIALS_RESTRICTION_SET", 
    "InvalidStringValueException", 
    "LOG_CURRENT_EXCEPTION", 
    "SoftException", 
    "TextRestrictionsBasic", 
    "TextRestrictionsCT", 
    "TextRestrictionsChinese", 
    "TextRestrictionsKorea", 
    "TextRestrictionsSandbox", 
    "_ACCOUNT_NAME_MAX_LENGTH", 
    "_ACCOUNT_NAME_MIN_LENGTH", 
    "_ACCOUNT_NAME_MIN_LENGTH_REG", 
    "_ACCOUNT_NAME_RE", 
    "_CLAN_ABBREV_MAX_LENGTH", 
    "_CLAN_ABBREV_RE", 
    "_CLAN_NAME_MAX_LENGTH", 
    "_LOGIN_NAME_MAX_LENGTH", 
    "_LOGIN_NAME_MIN_LENGTH", 
    "_LOGIN_NAME_RE", 
    "_MAX_NORMALIZED_NAME_BYTES", 
    "_REQUIRE_NORMALIZED_CLAN_ABBREV", 
    "_UPPERCASE_CLAN_ABBREV", 
    "_decode_utf8_len_byte", 
    "_is_utf8_first_byte", 
    "_is_utf8_one_byte", 
    "absolute_import", 
    "chr", 
    "escapeSQL", 
    "forgeAccountNormalizedName", 
    "getClanAbbrevMaxLength", 
    "isAccountLoginValid", 
    "isAccountNameValid", 
    "isChannelNameValid", 
    "isClanAbbrevValid", 
    "isClanNameValid", 
    "lrange", 
    "normalize_utf8", 
    "normalizedAccountLogin", 
    "normalizedAccountName", 
    "normalizedClanAbbrev", 
    "normalizedClanName", 
    "normalized_unicode_trim", 
    "normalized_unicode_trim_and_lowercase", 
    "normalized_unicode_trim_u", 
    "re", 
    "strtobool", 
    "textRestrictions", 
    "truncate_utf8", 
    "unicode", 
    "unicode_from_utf8", 
    "unicodedata", 
    "unpackByte", 
    "utf8_accepted", 
    "xrange"
  ]
}

### external_strings_utils.CLAN_DESCR_MAX_BYTES

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### external_strings_utils.CLAN_DESCR_MAX_LENGTH

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### external_strings_utils.CLAN_MOTTO_MAX_BYTES

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### external_strings_utils.CLAN_MOTTO_MAX_LENGTH

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### external_strings_utils.CREDENTIALS_RESTRICTION

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "BASIC", 
    "CHINESE", 
    "CT", 
    "KOREA", 
    "SANDBOX"
  ], 
  "bases": []
}

### external_strings_utils.CREDENTIALS_RESTRICTION_SET

- Kind: redacted_sensitive
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_collected": false, 
  "value_type": "__builtin__.int"
}

### external_strings_utils.InvalidStringValueException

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

### external_strings_utils.LOG_CURRENT_EXCEPTION

- Kind: function
- Signature: (tags=())
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### external_strings_utils.SoftException

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [], 
  "bases": [
    "exceptions.Exception"
  ]
}

### external_strings_utils.TextRestrictionsBasic

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 18, 
  "attribute_names": [
    "ACCOUNT_NAME_MAX_LENGTH", 
    "ACCOUNT_NAME_MIN_LENGTH", 
    "ACCOUNT_NAME_MIN_LENGTH_REG", 
    "ACCOUNT_NAME_RE", 
    "CLAN_ABBREV_MAX_LENGTH", 
    "CLAN_ABBREV_RE", 
    "CLAN_DESCR_MAX_LENGTH", 
    "CLAN_MOTTO_MAX_LENGTH", 
    "CLAN_NAME_MAX_LENGTH", 
    "LOGIN_NAME_MAX_LENGTH", 
    "LOGIN_NAME_MIN_LENGTH", 
    "LOGIN_NAME_RE", 
    "REQUIRE_NORMALIZED_CLAN_ABBREV", 
    "UPPERCASE_CLAN_ABBREV"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### external_strings_utils.TextRestrictionsCT

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 19, 
  "attribute_names": [
    "ACCOUNT_NAME_MAX_LENGTH", 
    "ACCOUNT_NAME_MIN_LENGTH", 
    "ACCOUNT_NAME_MIN_LENGTH_REG", 
    "ACCOUNT_NAME_RE", 
    "CLAN_ABBREV_MAX_LENGTH", 
    "CLAN_ABBREV_RE", 
    "CLAN_DESCR_MAX_LENGTH", 
    "CLAN_MOTTO_MAX_LENGTH", 
    "CLAN_NAME_MAX_LENGTH", 
    "CT_POSTFIX_LENGTH", 
    "LOGIN_NAME_MAX_LENGTH", 
    "LOGIN_NAME_MIN_LENGTH", 
    "LOGIN_NAME_RE", 
    "REQUIRE_NORMALIZED_CLAN_ABBREV", 
    "UPPERCASE_CLAN_ABBREV"
  ], 
  "bases": [
    "external_strings_utils.TextRestrictionsBasic"
  ]
}

### external_strings_utils.TextRestrictionsChinese

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 18, 
  "attribute_names": [
    "ACCOUNT_NAME_MAX_LENGTH", 
    "ACCOUNT_NAME_MIN_LENGTH", 
    "ACCOUNT_NAME_MIN_LENGTH_REG", 
    "ACCOUNT_NAME_RE", 
    "CLAN_ABBREV_MAX_LENGTH", 
    "CLAN_ABBREV_RE", 
    "CLAN_DESCR_MAX_LENGTH", 
    "CLAN_MOTTO_MAX_LENGTH", 
    "CLAN_NAME_MAX_LENGTH", 
    "LOGIN_NAME_MAX_LENGTH", 
    "LOGIN_NAME_MIN_LENGTH", 
    "LOGIN_NAME_RE", 
    "REQUIRE_NORMALIZED_CLAN_ABBREV", 
    "UPPERCASE_CLAN_ABBREV"
  ], 
  "bases": [
    "external_strings_utils.TextRestrictionsBasic"
  ]
}

### external_strings_utils.TextRestrictionsKorea

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 18, 
  "attribute_names": [
    "ACCOUNT_NAME_MAX_LENGTH", 
    "ACCOUNT_NAME_MIN_LENGTH", 
    "ACCOUNT_NAME_MIN_LENGTH_REG", 
    "ACCOUNT_NAME_RE", 
    "CLAN_ABBREV_MAX_LENGTH", 
    "CLAN_ABBREV_RE", 
    "CLAN_DESCR_MAX_LENGTH", 
    "CLAN_MOTTO_MAX_LENGTH", 
    "CLAN_NAME_MAX_LENGTH", 
    "LOGIN_NAME_MAX_LENGTH", 
    "LOGIN_NAME_MIN_LENGTH", 
    "LOGIN_NAME_RE", 
    "REQUIRE_NORMALIZED_CLAN_ABBREV", 
    "UPPERCASE_CLAN_ABBREV"
  ], 
  "bases": [
    "external_strings_utils.TextRestrictionsChinese"
  ]
}

### external_strings_utils.TextRestrictionsSandbox

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 19, 
  "attribute_names": [
    "ACCOUNT_NAME_MAX_LENGTH", 
    "ACCOUNT_NAME_MIN_LENGTH", 
    "ACCOUNT_NAME_MIN_LENGTH_REG", 
    "ACCOUNT_NAME_RE", 
    "CLAN_ABBREV_MAX_LENGTH", 
    "CLAN_ABBREV_RE", 
    "CLAN_DESCR_MAX_LENGTH", 
    "CLAN_MOTTO_MAX_LENGTH", 
    "CLAN_NAME_MAX_LENGTH", 
    "LOGIN_NAME_MAX_LENGTH", 
    "LOGIN_NAME_MIN_LENGTH", 
    "LOGIN_NAME_RE", 
    "REQUIRE_NORMALIZED_CLAN_ABBREV", 
    "SANDBOX_POSTFIX_LENGTH", 
    "UPPERCASE_CLAN_ABBREV"
  ], 
  "bases": [
    "external_strings_utils.TextRestrictionsBasic"
  ]
}

### external_strings_utils._ACCOUNT_NAME_MAX_LENGTH

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### external_strings_utils._ACCOUNT_NAME_MIN_LENGTH

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### external_strings_utils._ACCOUNT_NAME_MIN_LENGTH_REG

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### external_strings_utils._CLAN_ABBREV_MAX_LENGTH

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### external_strings_utils._CLAN_NAME_MAX_LENGTH

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### external_strings_utils._LOGIN_NAME_MAX_LENGTH

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### external_strings_utils._LOGIN_NAME_MIN_LENGTH

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### external_strings_utils._MAX_NORMALIZED_NAME_BYTES

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### external_strings_utils._REQUIRE_NORMALIZED_CLAN_ABBREV

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.bool"
}

### external_strings_utils._UPPERCASE_CLAN_ABBREV

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.bool"
}

### external_strings_utils._decode_utf8_len_byte

- Kind: function
- Signature: (byte)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### external_strings_utils._is_utf8_first_byte

- Kind: function
- Signature: (byte)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### external_strings_utils._is_utf8_one_byte

- Kind: function
- Signature: (byte)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### external_strings_utils.chr

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

unichr(i) -> Unicode character

Return a Unicode string of one character with ordinal i; 0 <= i <= 0x10ffff.

Attributes JSON:
{
  "callable": true
}

### external_strings_utils.escapeSQL

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### external_strings_utils.forgeAccountNormalizedName

- Kind: function
- Signature: (origNormalizedName, centerID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### external_strings_utils.getClanAbbrevMaxLength

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### external_strings_utils.isAccountLoginValid

- Kind: function
- Signature: (text)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### external_strings_utils.isAccountNameValid

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### external_strings_utils.isChannelNameValid

- Kind: function
- Signature: (channelName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### external_strings_utils.isClanAbbrevValid

- Kind: function
- Signature: (abbrev)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### external_strings_utils.isClanNameValid

- Kind: function
- Signature: (text)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### external_strings_utils.lrange

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

range(stop) -> list of integers
range(start, stop[, step]) -> list of integers

Return a list containing an arithmetic progression of integers.
range(i, j) returns [i, i+1, i+2, ..., j-1]; start (!) defaults to 0.
When step is given, it specifies the increment (or decrement).
For example, range(4) returns [0, 1, 2, 3].  The end point is omitted!
These are exactly the valid indices for a list of 4 elements.

Attributes JSON:
{
  "callable": true
}

### external_strings_utils.normalize_utf8

- Kind: function
- Signature: (utf8str)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### external_strings_utils.normalizedAccountLogin

- Kind: function
- Signature: (text)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### external_strings_utils.normalizedAccountName

- Kind: function
- Signature: (text)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### external_strings_utils.normalizedClanAbbrev

- Kind: function
- Signature: (abbrev)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### external_strings_utils.normalizedClanName

- Kind: function
- Signature: (text)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### external_strings_utils.normalized_unicode_trim

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### external_strings_utils.normalized_unicode_trim_and_lowercase

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### external_strings_utils.normalized_unicode_trim_u

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### external_strings_utils.strtobool

- Kind: function
- Signature: (val)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### external_strings_utils.truncate_utf8

- Kind: function
- Signature: (utf8str, maxbytes)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### external_strings_utils.unicode

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

unicode(object='') -> unicode object
unicode(string[, encoding[, errors]]) -> unicode object

Create a new Unicode object from the given encoded string.
encoding defaults to the current default string encoding.
errors can be 'strict', 'replace' or 'ignore' and defaults to 'strict'.

Attributes JSON:
{
  "attribute_count": 66, 
  "attribute_names": [
    "_formatter_field_name_split", 
    "_formatter_parser", 
    "capitalize", 
    "center", 
    "count", 
    "decode", 
    "encode", 
    "endswith", 
    "expandtabs", 
    "find", 
    "format", 
    "index", 
    "isalnum", 
    "isalpha", 
    "isdecimal", 
    "isdigit", 
    "islower", 
    "isnumeric", 
    "isspace", 
    "istitle", 
    "isupper", 
    "join", 
    "ljust", 
    "lower", 
    "lstrip", 
    "partition", 
    "replace", 
    "rfind", 
    "rindex", 
    "rjust", 
    "rpartition", 
    "rsplit", 
    "rstrip", 
    "split", 
    "splitlines", 
    "startswith", 
    "strip", 
    "swapcase", 
    "title", 
    "translate", 
    "upper", 
    "zfill"
  ], 
  "bases": [
    "__builtin__.basestring"
  ]
}

### external_strings_utils.unicode_from_utf8

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### external_strings_utils.unpackByte

- Kind: function
- Signature: (char)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### external_strings_utils.utf8_accepted

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### external_strings_utils.xrange

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

xrange(stop) -> xrange object
xrange(start, stop[, step]) -> xrange object

Like range(), but instead of returning a list, returns an object that
generates the numbers in the range on demand.  For looping, this is 
slightly faster than range() and more memory efficient.

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [], 
  "bases": [
    "__builtin__.object"
  ]
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- external_strings_utils.InvalidStringValueException — INHERITS → soft_exception.SoftException (Runtime class __bases__)
- external_strings_utils.SoftException — INHERITS → exceptions.Exception (Runtime class __bases__)
- external_strings_utils.TextRestrictionsBasic — INHERITS → __builtin__.object (Runtime class __bases__)
- external_strings_utils.TextRestrictionsCT — INHERITS → external_strings_utils.TextRestrictionsBasic (Runtime class __bases__)
- external_strings_utils.TextRestrictionsChinese — INHERITS → external_strings_utils.TextRestrictionsBasic (Runtime class __bases__)
- external_strings_utils.TextRestrictionsKorea — INHERITS → external_strings_utils.TextRestrictionsChinese (Runtime class __bases__)
- external_strings_utils.TextRestrictionsSandbox — INHERITS → external_strings_utils.TextRestrictionsBasic (Runtime class __bases__)
- external_strings_utils.unicode — INHERITS → __builtin__.basestring (Runtime class __bases__)
- external_strings_utils.xrange — INHERITS → __builtin__.object (Runtime class __bases__)
- external_strings_utils — IMPORTS → re (Runtime module namespace reference)
- external_strings_utils — IMPORTS → unicodedata (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-12T22:40:28Z | runtime_introspection | Read-only REPL inventory: 53 symbols and 11 relationships.
