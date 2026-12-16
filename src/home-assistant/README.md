# Home Assistant

The dashboard will use the shared [translation catalogs](../translations/). Keep editable Jinja sources in `templates/` and place rendered files under `generated/<language>/` when the first dashboard is added.

Bind measurements to entity IDs independently of display labels. For example, switching the pressure label from English to German should leave the same entity selected.

Check each dashboard language against both firmware languages. Verify that missing optional modules produce no cards or unresolved references, and that unavailable readings are distinguishable from zero.
