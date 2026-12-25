> Extracted verbatim from baseline `skills/nordcraft/SKILL.md` at `v0.0.0-baseline` (split from formula-catalogue.md in Phase 2 for size).

### Full formula list (98) — `@toddle/<id>`, arguments in positional order
| Formula | Arguments (in order) | Description |
|---|---|---|
| `@toddle/Id` | — | Generate a unique, consistent identifier. |
| `@toddle/absolute` | Value | Get the absolute value of a Number. |
| `@toddle/add` | 0, 1 | Get the sum of multiple numbers. |
| `@toddle/append` | Array, Item | Add an element to the end of an Array. |
| `@toddle/boolean` | Input | Convert a value of any type to a Boolean. |
| `@toddle/branchName` | — | Get the name of the current branch. For production, the branch name is 'main'. |
| `@toddle/canShare` | URL, Title, Text | Return a Boolean indicating whether the provided data can be shared (with the "Share" action). |
| `@toddle/capitalize` | String | Capitalize a string: make the first letter uppercase whilst keeping the rest lowercase. |
| `@toddle/clamp` | Value, Min, Max | Limit a value to a specified Min and Max value. |
| `@toddle/concatenate` | 0 | Concatenate two or more values. |
| `@toddle/currentURL` | — | Return the current URL of the browser. Use the "Parse URL" formula for working with the URL. |
| `@toddle/dateFromString` | Date string | Convert a string to a Date. |
| `@toddle/dateFromTimestamp` | Timestamp | Convert a timestamp (milliseconds) to a Date. |
| `@toddle/decodeBase64` | Base64 value | Deocde a base64 string to utf-8. |
| `@toddle/decodeURIComponent` | EncodedURI | Decode a URI component that was previously encoded with the Encode URI Component formula. |
| `@toddle/defaultTo` | 0, 1 | Return the first value that is not false/null/undefined (Nordcraft truthiness — `""` and `0` qualify). |
| `@toddle/deleteKey` | Object, Path | Return a copy of the input Object or Array without the specified key. |
| `@toddle/divide` | Dividend, Divisor | Perform a division calculation. |
| `@toddle/drop` | Array, Count | Remove items from the beginning of an Array or String. |
| `@toddle/dropLast` | Array, Count | Remove item(s) from the end of an Array or String. |
| `@toddle/encodeBase64` | Value | Encode a string to base64. |
| `@toddle/encodeJSON` | Data, Indent | Encode data as JSON. |
| `@toddle/encodeURIComponent` | URIComponent | Encode a URI component, escaping certain characters to their UTF-8 representation. |
| `@toddle/entries` | Object | Get an Array of entries from a given Object. |
| `@toddle/equals` | First, Second | Compute if values are identical. |
| `@toddle/every` | Array, Formula | Run a formula returns for all items in an Array. |
| `@toddle/filter` | Array, Formula | Return a new Array containing only the elements for which the provided formula evaluates to True. |
| `@toddle/find` | Array, Formula | Search through an Array of items and apply a formula to each item, to return the first item where the provided formula returns True. |
| `@toddle/findIndex` | Array, Formula | Search through an Array of items and apply a formula to each item, to return the index of the first item where the formula returns True. |
| `@toddle/findLast` | Array, Formula | Search through an Array of items and apply a formula to each item, to return the last item where the formula returns True. |
| `@toddle/first` | Array | Return the first item in an Array or the first character in a String. |
| `@toddle/flatten` | Array | Flatten a nested Array. |
| `@toddle/formatDate` | Date, Locale(s), Options | Format a date using the Intl.DateTimeFormat API. See the [DateTimeFormat docs on MDN](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Intl/DateTimeFormat/DateTimeFormat). |
| `@toddle/formatNumber` | Input, Locale(s), Options | Format a Number using the Intl.NumberFormat API. See the [NumberFormat docs on MDN](). |
| `@toddle/fromEntries` | Array | Transform an Array of key-value pairs into an Object. This formula is the reverse of Entries. |
| `@toddle/get` | Object, Path | Extract a value from an Object, Array or String at the specified path. |
| `@toddle/getCookie` | Cookie name | Get the value of a cookie by name. This formula is available both server-side and client-side. Http-Only cookies will only be available server-side. |
| `@toddle/getElementById` | Id | Return a DOM element with a given id. |
| `@toddle/getFromLocalStorage` | Key | Read a value from local storage with the provided key. |
| `@toddle/getFromSessionStorage` | Key | Read a value from session storage with the provided key. |
| `@toddle/getHttpOnlyCookie` | Cookie name | Get the value of an Http-Only cookie by name. This formula is only intended to be used server-side for SSR/proxied API requests to read Http-Only cookies. |
| `@toddle/greaterOrEqueal` | First, Second | Compute whether a value is larger than or equal to another value. |
| `@toddle/greaterThan` | First, Second | Compute if a value is larger than another value. |
| `@toddle/groupBy` | Array, Formula | Group an Array of items into an Object based on a grouping formula. |
| `@toddle/includes` | Array, Item | Test if an Array or String includes a specific item or value.and [String.prototype.includes on MDN]() for more information. |
| `@toddle/indexOf` | Array, Item | Find the index of a specific item in an Array or String.and [String.prototype.indexOf on MDN]() for more information. |
| `@toddle/isServer` | — | Get information about whether formulas are currently evaluated server-side or client-side. |
| `@toddle/join` | Array, Separator | Combine an Array of Strings into a single String. |
| `@toddle/json` | Input, Indentation | Convert a value into a JSON String. |
