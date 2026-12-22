# How can I convert decimal?

# How can I convert decimal?

During investigation you may find logs or other data with decimal-encoded strings - we can leverage the format() function to convert to data.  

```vql
LET decimal = (86,101,108,111,99,105,114,97,112,116,111,114,32,99,97,110,32,100,101,99,111,100,101,32,100,101,99,105,109,97,108,32,101,110,99,111,100,101,100,32,115,116,114,105,110,103,115,46)

LET convert_decimal(data) = SELECT format(format='%c',args=_value) as Value FROM foreach(row=data)

SELECT join(array=convert_decimal(data=decimal).Value,sep='') as Data FROM scope()

```
The query returns:

```text
[
 {
  "Data": "Velociraptor can decode decimal encoded strings."
 }
]
```




