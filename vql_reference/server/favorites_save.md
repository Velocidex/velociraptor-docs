# favorites_save



{{< vql-meta type="Function" platforms="all" source_url="https://github.com/Velocidex/velociraptor/blob/master/vql/server/favorites/create.go#L100" source_label="vql/server/favorites/create.go:100" >}}

Arg | Description | Type
----|-------------|-----
name|A name for this collection template.|string (required)
description|A description for the template.|string
specs|The collection request spec that will be saved. We use this to create the new collection.|Any (required)
type|The type of favorite.|string (required)
### Description

Save a collection into the favorites.

Velociraptor allows the user to save a collection into their
"Favorite" list. This allows them to quickly and easily pick a
previously used collection.

This VQL function provides an interface for this functionality.

### Notes

A favorite belongs to the calling user - this function will
update the favorite for the calling user only.



