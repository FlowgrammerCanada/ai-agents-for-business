# Storage and handoffs for CRM and Follow-Up

> For the AI builder. Follow the selected route in the [storage setup](SETUP.md).

**Read.** Use an assigned Prospecting export for the account and evidence. Check independently for an actual conversation and current contact restrictions.

**Save.** Save the verified account, proposed next action, due state and draft or hold. A stop request removes the draft and due date. Use the role’s existing output contract and owner review. For Statebase, use an approved native handoff, with unrelated source material and credentials left out. Keep the full reviewable artifact where the owner can open it. File and existing-system routes use the same field map.

## Save and reopen your own result

Open an approved store first. Follow [the storage setup](SETUP.md) if you need to connect it. Use a native handoff from your own draft and review, not an answer file from the example folder. Use the approved project, role name, task ID, exact version and saved file path. Keep the original file.

If using the Python helper, run `python3 storage/statebase_adapter.py save-handoff --help` and `python3 storage/statebase_adapter.py read-handoff --help` from the role folder to see the available options. Use a new filename for the recovered copy. Open it and compare its task, version, decision and allowed use with your original. A new role should receive only the approved handoff and the new assignment’s own evidence.
