# Shadows of the Yar

## Verification

- Use Ren'Py SDK 8.x. `.renpy-version` stores a local SDK path, not a version pin. Pass the repository root, not `game/`, as the project directory.
- With the SDK in the parent directory, run `..\renpy.exe . lint` from the repo root, then `..\renpy.exe .` to play through each changed choice until the branches rejoin.

## Story and saves

- In `game/script.rpy`, search for indented `label` statements too. Branches mix explicit jumps and fall-through: `dont_tell_about_blood_trail` flows directly into `continue_after_blood_trail`.
- Keep the saved flag `sillouette` distinct from the label `tell_about_silhouette`. Renaming the flag requires migrating existing saves.
- Keep `config.save_directory` in `game/options.rpy` stable across version bumps so players retain access to saves.

## Interface

- In `game/screens.rpy`, `main_menu` draws the background and overlay; edit `navigation` for the buttons.
- `quick_menu` is shared. Check the `touch` override for `quick_button` in `game/screens.rpy` and the `touch()` and `small()` overrides in `game/gui.rpy`.
