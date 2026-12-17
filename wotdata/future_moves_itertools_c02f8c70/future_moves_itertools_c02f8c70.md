# future.moves.itertools runtime API

- Module: future.moves.itertools
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:03:33Z
- Symbols: 23
- Resources: 0

## Runtime symbols

### future.moves.itertools

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 23, 
  "attribute_names": [
    "absolute_import", 
    "chain", 
    "combinations", 
    "combinations_with_replacement", 
    "compress", 
    "count", 
    "cycle", 
    "dropwhile", 
    "filterfalse", 
    "groupby", 
    "ifilter", 
    "ifilterfalse", 
    "imap", 
    "islice", 
    "izip", 
    "izip_longest", 
    "permutations", 
    "product", 
    "repeat", 
    "starmap", 
    "takewhile", 
    "tee", 
    "zip_longest"
  ]
}

### future.moves.itertools.chain

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

chain(*iterables) --> chain object

Return a chain object whose .next() method returns elements from the
first iterable until it is exhausted, then elements from the next
iterable, until all of the iterables are exhausted.

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "from_iterable", 
    "next"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### future.moves.itertools.combinations

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

combinations(iterable, r) --> combinations object

Return successive r-length combinations of elements in the iterable.

combinations(range(4), 3) --> (0,1,2), (0,1,3), (0,2,3), (1,2,3)

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "next"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### future.moves.itertools.combinations_with_replacement

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

combinations_with_replacement(iterable, r) --> combinations_with_replacement object

Return successive r-length combinations of elements in the iterable
allowing individual elements to have successive repeats.
combinations_with_replacement('ABC', 2) --> AA AB AC BB BC CC

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "next"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### future.moves.itertools.compress

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

compress(data, selectors) --> iterator over selected data

Return data elements corresponding to true selector elements.
Forms a shorter iterator from selected data elements using the
selectors to choose the data elements.

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "next"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### future.moves.itertools.count

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

count(start=0, step=1) --> count object

Return a count object whose .next() method returns consecutive values.
Equivalent to:

    def count(firstval=0, step=1):
        x = firstval
        while 1:
            yield x
            x += step


Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "next"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### future.moves.itertools.cycle

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

cycle(iterable) --> cycle object

Return elements from the iterable until it is exhausted.
Then repeat the sequence indefinitely.

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "next"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### future.moves.itertools.dropwhile

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

dropwhile(predicate, iterable) --> dropwhile object

Drop items from the iterable while predicate(item) is true.
Afterwards, return every element until the iterable is exhausted.

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "next"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### future.moves.itertools.filterfalse

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

ifilterfalse(function or None, sequence) --> ifilterfalse object

Return those items of sequence for which function(item) is false.
If function is None, return the items that are false.

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "next"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### future.moves.itertools.groupby

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

groupby(iterable[, keyfunc]) -> create an iterator which returns
(key, sub-iterator) grouped by each value of key(value).


Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "next"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### future.moves.itertools.ifilter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

ifilter(function or None, sequence) --> ifilter object

Return those items of sequence for which function(item) is true.
If function is None, return the items that are true.

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "next"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### future.moves.itertools.ifilterfalse

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

ifilterfalse(function or None, sequence) --> ifilterfalse object

Return those items of sequence for which function(item) is false.
If function is None, return the items that are false.

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "next"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### future.moves.itertools.imap

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

imap(func, *iterables) --> imap object

Make an iterator that computes the function using arguments from
each of the iterables.  Like map() except that it returns
an iterator instead of a list and that it stops when the shortest
iterable is exhausted instead of filling in None for shorter
iterables.

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "next"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### future.moves.itertools.islice

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

islice(iterable, [start,] stop [, step]) --> islice object

Return an iterator whose next() method returns selected values from an
iterable.  If start is specified, will skip all preceding elements;
otherwise, start defaults to zero.  Step defaults to one.  If
specified as another value, step determines how many values are 
skipped between successive calls.  Works like a slice() on a list
but returns an iterator.

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "next"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### future.moves.itertools.izip

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

izip(iter1 [,iter2 [...]]) --> izip object

Return a izip object whose .next() method returns a tuple where
the i-th element comes from the i-th iterable argument.  The .next()
method continues until the shortest iterable in the argument sequence
is exhausted and then it raises StopIteration.  Works like the zip()
function but consumes less memory by returning an iterator instead of
a list.

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "next"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### future.moves.itertools.izip_longest

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

izip_longest(iter1 [,iter2 [...]], [fillvalue=None]) --> izip_longest object

Return an izip_longest object whose .next() method returns a tuple where
the i-th element comes from the i-th iterable argument.  The .next()
method continues until the longest iterable in the argument sequence
is exhausted and then it raises StopIteration.  When the shorter iterables
are exhausted, the fillvalue is substituted in their place.  The fillvalue
defaults to None or can be specified by a keyword argument.


Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "next"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### future.moves.itertools.permutations

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

permutations(iterable[, r]) --> permutations object

Return successive r-length permutations of elements in the iterable.

permutations(range(3), 2) --> (0,1), (0,2), (1,0), (1,2), (2,0), (2,1)

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "next"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### future.moves.itertools.product

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

product(*iterables) --> product object

Cartesian product of input iterables.  Equivalent to nested for-loops.

For example, product(A, B) returns the same as:  ((x,y) for x in A for y in B).
The leftmost iterators are in the outermost for-loop, so the output tuples
cycle in a manner similar to an odometer (with the rightmost element changing
on every iteration).

To compute the product of an iterable with itself, specify the number
of repetitions with the optional repeat keyword argument. For example,
product(A, repeat=4) means the same as product(A, A, A, A).

product('ab', range(3)) --> ('a',0) ('a',1) ('a',2) ('b',0) ('b',1) ('b',2)
product((0,1), (0,1), (0,1)) --> (0,0,0) (0,0,1) (0,1,0) (0,1,1) (1,0,0) ...

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "next"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### future.moves.itertools.repeat

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

repeat(object [,times]) -> create an iterator which returns the object
for the specified number of times.  If not specified, returns the object
endlessly.

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "next"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### future.moves.itertools.starmap

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

starmap(function, sequence) --> starmap object

Return an iterator whose values are returned from the function evaluated
with an argument tuple taken from the given sequence.

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "next"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### future.moves.itertools.takewhile

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

takewhile(predicate, iterable) --> takewhile object

Return successive entries from an iterable as long as the 
predicate evaluates to true for each entry.

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "next"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### future.moves.itertools.tee

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

tee(iterable, n=2) --> tuple of n independent iterators.

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "callable_type": "__builtin__.builtin_function_or_method", 
    "doc_signature": "tee(iterable, n=2) --> tuple of n independent iterators.", 
    "kind": "native_callable"
  }
}

### future.moves.itertools.zip_longest

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

izip_longest(iter1 [,iter2 [...]], [fillvalue=None]) --> izip_longest object

Return an izip_longest object whose .next() method returns a tuple where
the i-th element comes from the i-th iterable argument.  The .next()
method continues until the longest iterable in the argument sequence
is exhausted and then it raises StopIteration.  When the shorter iterables
are exhausted, the fillvalue is substituted in their place.  The fillvalue
defaults to None or can be specified by a keyword argument.


Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "next"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- future.moves.itertools.chain — INHERITS → __builtin__.object (Runtime class __bases__)
- future.moves.itertools.combinations_with_replacement — INHERITS → __builtin__.object (Runtime class __bases__)
- future.moves.itertools.combinations — INHERITS → __builtin__.object (Runtime class __bases__)
- future.moves.itertools.compress — INHERITS → __builtin__.object (Runtime class __bases__)
- future.moves.itertools.count — INHERITS → __builtin__.object (Runtime class __bases__)
- future.moves.itertools.cycle — INHERITS → __builtin__.object (Runtime class __bases__)
- future.moves.itertools.dropwhile — INHERITS → __builtin__.object (Runtime class __bases__)
- future.moves.itertools.filterfalse — INHERITS → __builtin__.object (Runtime class __bases__)
- future.moves.itertools.groupby — INHERITS → __builtin__.object (Runtime class __bases__)
- future.moves.itertools.ifilterfalse — INHERITS → __builtin__.object (Runtime class __bases__)
- future.moves.itertools.ifilter — INHERITS → __builtin__.object (Runtime class __bases__)
- future.moves.itertools.imap — INHERITS → __builtin__.object (Runtime class __bases__)
- future.moves.itertools.islice — INHERITS → __builtin__.object (Runtime class __bases__)
- future.moves.itertools.izip_longest — INHERITS → __builtin__.object (Runtime class __bases__)
- future.moves.itertools.izip — INHERITS → __builtin__.object (Runtime class __bases__)
- future.moves.itertools.permutations — INHERITS → __builtin__.object (Runtime class __bases__)
- future.moves.itertools.product — INHERITS → __builtin__.object (Runtime class __bases__)
- future.moves.itertools.repeat — INHERITS → __builtin__.object (Runtime class __bases__)
- future.moves.itertools.starmap — INHERITS → __builtin__.object (Runtime class __bases__)
- future.moves.itertools.takewhile — INHERITS → __builtin__.object (Runtime class __bases__)
- future.moves.itertools.zip_longest — INHERITS → __builtin__.object (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:03:33Z | runtime_introspection | Read-only REPL inventory: 23 symbols and 21 relationships.
